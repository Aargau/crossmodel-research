"""Freeze or check listed handoff files. Keep the printed digest separately.

Use a stable local directory. Add --exact on both ends to check directory
entries too. Neither mode authenticates the author or checks file metadata.
"""

import argparse
import hashlib
import json
import os
import re
import stat
from pathlib import Path, PurePosixPath


def checked(path, *, directory=False, new=False):
    """Inspect every component before resolving any links."""
    path = Path(path)
    if ".." in path.parts or path.drive.startswith("\\") or (path.anchor and not path.is_absolute()):
        raise ValueError(f"ambiguous path: {path}")
    path = path.absolute()
    for part in path.parts[1:]:
        # Apply Windows naming rules even on POSIX and pre-3.13 Python.
        stem = part.partition(".")[0].rstrip(" ").upper()
        if (part.endswith((" ", ".")) or re.search(r'[\x00-\x1f<>:"/\\|?*]', part)
                or re.fullmatch(r"CON|PRN|AUX|NUL|CONIN\$|CONOUT\$|(?:COM|LPT)[1-9¹²³]", stem)):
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


def check_entries(root, names):
    # Keep names case-sensitive even when the host filesystem folds case.
    children = {}
    for name in names:
        path = PurePosixPath(name)
        while path.name:
            children.setdefault(path.parent, set()).add(path.name)
            path = path.parent
    # Check parent listings before opening any of their listed subdirectories.
    for directory in sorted(children, key=lambda path: path.parts):
        wanted = children[directory]
        found = set(os.listdir(checked(root / directory, directory=True)))
        if found - wanted:
            raise ValueError(f"unexpected entry in {directory}: {min(found - wanted)!r}")
        if wanted - found:
            raise ValueError(f"missing entry in {directory}: {min(wanted - found)!r}")


def snapshot(root, names, *, exact=False):
    seen = set()
    for name in names:
        if (not name or "\\" in name or ":" in name or name.casefold() in seen
                or any(part in ("", ".", "..") for part in name.split("/"))):
            raise ValueError(f"invalid or duplicate relative file name: {name!r}")
        seen.add(name.casefold())
    if exact:
        check_entries(root, names)
    return {name: digest(checked(root / name).read_bytes()) for name in names}


def encode(hashes):
    return (json.dumps(hashes, sort_keys=True, separators=(",", ":")) + "\n").encode("ascii")


def main():
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    modes = cli.add_subparsers(dest="mode", required=True)
    freeze = modes.add_parser("freeze", allow_abbrev=False)
    verify = modes.add_parser("verify", allow_abbrev=False)
    for mode in (freeze, verify):
        mode.add_argument("--exact", action="store_true",
                          help="require only listed files and their directories, with manifest outside root")
        mode.add_argument("root")
        mode.add_argument("manifest")
    freeze.add_argument("files", nargs="+")
    verify.add_argument("--digest", required=True)
    args = cli.parse_args()
    try:
        manifest = checked(args.manifest, new=args.mode == "freeze")
        if args.mode == "verify":
            data = manifest.read_bytes()
            if digest(data) != args.digest.lower():
                raise ValueError("manifest digest mismatch")
            expected = json.loads(data)
            if (not isinstance(expected, dict) or not expected or encode(expected) != data
                    or not all(isinstance(v, str) and re.fullmatch("[0-9a-f]{64}", v)
                               for v in expected.values())):
                raise ValueError("invalid manifest")

        root = checked(args.root, directory=True)
        if args.exact and (root == manifest or any(root.samefile(p) for p in manifest.parents)):
            raise ValueError("exact mode requires the manifest outside root")
        if args.mode == "freeze":
            data = encode(snapshot(root, args.files, exact=args.exact))
            with manifest.open("xb") as output:
                output.write(data)
            print(digest(data))
            return

        for name, value in snapshot(root, expected, exact=args.exact).items():
            if value != expected[name]:
                raise ValueError(f"file digest mismatch: {name}")
        print(f"Verified {len(expected)} file(s)")
    except (OSError, ValueError, RecursionError) as error:
        cli.error(str(error))


if __name__ == "__main__":
    main()
