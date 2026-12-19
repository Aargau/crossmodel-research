"""Freeze or check listed handoff files. Keep the printed digest separately.

Use a stable local directory. This checks bytes, not authorship or unlisted files.
"""

import argparse
import hashlib
import json
import ntpath
import re
import stat
from pathlib import Path, PureWindowsPath


def checked(path, *, directory=False, new=False):
    """Inspect every component before resolving any links."""
    path = Path(path)
    if ".." in path.parts or path.drive.startswith("\\") or (path.anchor and not path.is_absolute()):
        raise ValueError(f"ambiguous path: {path}")
    path = path.absolute()
    for part in path.parts[1:]:
        reserved = (ntpath.isreserved(part) if hasattr(ntpath, "isreserved")
                    else PureWindowsPath(part).is_reserved())
        if reserved or ":" in part or part.endswith((" ", ".")):
            raise ValueError(f"invalid path component: {part}")
    target = path.parent if new else path
    for item in (*reversed(target.parents), target):
        info = item.lstat()
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise ValueError(f"link or reparse point: {item}")
    if target.resolve(strict=True) != target:
        raise ValueError(f"path alias: {target}")
    if new or directory:
        if not stat.S_ISDIR(info.st_mode):
            raise ValueError(f"expected directory: {target}")
    elif not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise ValueError(f"expected regular file without aliases: {path}")
    return path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def snapshot(root, names):
    hashes = {}
    seen = set()
    for name in names:
        if (not name or "\\" in name or ":" in name or name.casefold() in seen
                or any(part in ("", ".", "..") for part in name.split("/"))):
            raise ValueError(f"invalid or duplicate relative file name: {name!r}")
        seen.add(name.casefold())
        hashes[name] = digest(checked(root / name).read_bytes())
    return hashes


def encode(hashes):
    return (json.dumps(hashes, sort_keys=True, separators=(",", ":")) + "\n").encode("ascii")


def main():
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    modes = cli.add_subparsers(dest="mode", required=True)
    freeze = modes.add_parser("freeze")
    verify = modes.add_parser("verify", allow_abbrev=False)
    for mode in (freeze, verify):
        mode.add_argument("root")
        mode.add_argument("manifest")
    freeze.add_argument("files", nargs="+")
    verify.add_argument("--digest", required=True)
    args = cli.parse_args()
    try:
        root = checked(args.root, directory=True)
        if args.mode == "freeze":
            data = encode(snapshot(root, args.files))
            with checked(args.manifest, new=True).open("xb") as output:
                output.write(data)
            print(digest(data))
            return

        data = checked(args.manifest).read_bytes()
        if digest(data) != args.digest.lower():
            raise ValueError("manifest digest mismatch")
        expected = json.loads(data)
        if (not isinstance(expected, dict) or not expected or encode(expected) != data
                or not all(isinstance(v, str) and re.fullmatch("[0-9a-f]{64}", v)
                           for v in expected.values())):
            raise ValueError("invalid manifest")
        for name, value in snapshot(root, expected).items():
            if value != expected[name]:
                raise ValueError(f"file digest mismatch: {name}")
        print(f"Verified {len(expected)} file(s)")
    except (OSError, ValueError, RecursionError) as error:
        cli.error(str(error))


if __name__ == "__main__":
    main()
