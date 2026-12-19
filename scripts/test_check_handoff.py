"""Run with python -I -B -S scripts/test_check_handoff.py."""

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("check_handoff.py")


def sha(data):
    return hashlib.sha256(data).hexdigest()


class Handoff(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.base = Path(scratch.name).resolve()
        self.root = self.base / "packet"
        self.root.mkdir()
        self.file = self.root / "a.md"
        self.file.write_bytes(b"hello\r\n")
        self.manifest = self.base / "manifest.json"

    def call(self, mode, *args, success=True, root=None, manifest=None, error=None):
        result = subprocess.run(
            [sys.executable, "-I", "-B", "-S", SCRIPT, mode, root or self.root,
             manifest or self.manifest, *args], check=False, capture_output=True, text=True, timeout=15,
        )
        self.assertEqual(result.returncode, 0 if success else 2, result.stderr)
        if error:
            self.assertIn(error, result.stderr)
        return result.stdout.strip()

    def reject_exact(self, pin, *files, error=None):
        output = self.base / "rejected.json"
        self.call("freeze", "--exact", *files, manifest=output, success=False, error=error)
        self.assertFalse(output.exists())
        self.call("verify", "--exact", "--digest", pin, success=False, error=error)

    def test_exact_same_format_and_pin(self):
        sub = self.root / "sub/deep"
        sub.mkdir(parents=True)
        note = sub / ".note"
        note.write_bytes(b"proof")
        files = ["sub/deep/.note", "a.md"]
        pin = self.call("freeze", "--exact", *files)
        other = self.base / "default.json"
        self.assertEqual(pin, self.call("freeze", *files, manifest=other))
        self.assertEqual(self.manifest.read_bytes(), other.read_bytes())
        self.call("verify", "--digest", pin, "--exact", manifest=other)
        note.write_bytes(b"edited")
        self.call("verify", "--digest", pin, "--exact", success=False, error="file digest mismatch")
        note.unlink()
        self.reject_exact(pin, *files, error="missing entry")

    def test_only_exact_blocks_extra_entries(self):
        (self.root / "sub").mkdir()
        (self.root / "sub/b.md").write_bytes(b"b")
        files = ["a.md", "sub/b.md"]
        pin = self.call("freeze", *files)
        for name in [".hidden", "sub/extra", "sub/empty"]:
            with self.subTest(name=name):
                extra = self.root / name
                if name.endswith("empty"):
                    extra.mkdir()
                else:
                    extra.touch()
                self.call("verify", "--digest", pin)
                self.reject_exact(pin, *files, error="unexpected entry")
                if extra.is_dir():
                    extra.rmdir()
                else:
                    extra.unlink()

    def test_exact_checks_root_before_punctuation_names(self):
        child = self.root / "!proof"
        child.mkdir()
        (child / "b.md").write_bytes(b"b")
        files = ["a.md", "!proof/b.md"]
        pin = self.call("freeze", "--exact", *files)
        (self.root / "extra").touch()
        (child / "extra").touch()
        self.reject_exact(pin, *files, error="unexpected entry in .: 'extra'")

    def test_exact_spelling(self):
        (self.root / "Sub").mkdir()
        (self.root / "Sub/b.md").write_bytes(b"b")
        for files in [("A.md", "Sub/b.md"), ("a.md", "sub/b.md")]:
            data = json.dumps({files[0]: sha(self.file.read_bytes()), files[1]: sha(b"b")},
                              sort_keys=True, separators=(",", ":")) + "\n"
            self.manifest.write_bytes(data.encode())
            self.reject_exact(sha(data.encode()), *files)

    def test_exact_manifest_outside(self):
        inside = self.root / "inside.json"
        self.call("freeze", "a.md", "--exact", manifest=inside, success=False, error="outside root")
        self.assertFalse(inside.exists())
        pin = self.call("freeze", "a.md", manifest=inside)
        self.call("verify", "--digest", pin, manifest=inside)
        self.call("verify", "--exact", "--digest", pin, manifest=inside,
                  success=False, error="outside root")

    def test_digest_before_parse_or_root_access(self):
        self.manifest.write_bytes(b"invalid")
        self.call("verify", "--exact", "--digest", sha(b"different"), root=self.base / "missing",
                  success=False, error="manifest digest mismatch")

    def test_windows_reserved_components(self):
        for name in ["con.txt", "LPT¹.bin", "aux .log", "CONIN$", "bad|name", "a.md.", "a.md "]:
            self.call("freeze", name, success=False, error="invalid path component")

    def test_round_trip_exact_bytes(self):
        (self.root / "sub").mkdir()
        (self.root / "sub/b.md").write_bytes(b"\x00\xff")
        pin = self.call("freeze", "sub/b.md", "a.md")
        data = self.manifest.read_bytes()
        self.assertEqual(pin, sha(data))
        self.assertEqual(json.loads(data), {"a.md": sha(b"hello\r\n"), "sub/b.md": sha(b"\x00\xff")})
        self.call("verify", "--digest", pin)
        self.call("freeze", "a.md", success=False)
        self.assertEqual(self.manifest.read_bytes(), data)
        self.file.write_bytes(b"hello\n")
        self.call("verify", "--digest", pin, success=False)
        self.file.unlink()
        self.call("verify", "--digest", pin, success=False)

    def test_replacement_needs_new_pin(self):
        old = self.call("freeze", "a.md")
        self.manifest.unlink()
        self.file.write_bytes(b"new")
        new = self.call("freeze", "a.md")
        self.call("verify", success=False)
        self.call("verify", "--digest", old, success=False)
        self.call("verify", "--digest", new)

    def test_malformed_even_with_matching_pin(self):
        (self.base / "outside").write_bytes(self.file.read_bytes())
        value = sha(self.file.read_bytes())
        entry = f'"a.md":"{value}"'
        for text in ["{}", "[]", "{", '{"a.md":null}', f"{{{entry},{entry}}}",
                     f'{{"../outside":"{value}"}}', f'{{"..\\\\outside":"{value}"}}']:
            data = (text + "\n").encode()
            self.manifest.write_bytes(data)
            self.call("verify", "--digest", sha(data), success=False)

    def test_invalid_names_and_hardlinks(self):
        for name in ["../a.md", str(self.file), "a.md:stream", "./a.md", "A.md"]:
            self.call("freeze", "a.md", name, success=False)
        pin = self.call("freeze", "a.md")
        os.link(self.file, self.base / "alias")
        self.call("verify", "--digest", pin, success=False)
        self.reject_exact(pin, "a.md", error="expected regular file")

    def directory_alias(self, alias):
        if os.name == "nt":
            import _winapi
            _winapi.CreateJunction(str(self.root), str(alias))
        else:
            alias.symlink_to(self.root)

    def test_directory_alias(self):
        alias = self.base / "alias"
        pin = self.call("freeze", "a.md")
        self.directory_alias(alias)
        self.call("verify", "--digest", pin, root=alias, success=False)
        self.call("freeze", "a.md", manifest=alias / "new.json", success=False)
        self.assertFalse((self.root / "new.json").exists())

    def test_exact_directory_link_inside_packet(self):
        pin = self.call("freeze", "a.md")
        self.directory_alias(self.root / "loop")
        self.reject_exact(pin, "a.md", error="unexpected entry")
        self.call("freeze", "--exact", "a.md", "loop/a.md", success=False, error="link or reparse")

    @unittest.skipUnless(hasattr(os, "mkfifo"), "requires named pipes on disk")
    def test_exact_nonregular_file(self):
        pin = self.call("freeze", "a.md")
        self.file.unlink()
        os.mkfifo(self.file)
        self.reject_exact(pin, "a.md", error="expected regular file")

    def test_file_symlink(self):
        pin = self.call("freeze", "a.md")
        plain = self.base / "plain"
        self.file.rename(plain)
        try:
            self.file.symlink_to(plain)
        except OSError as error:
            self.skipTest(str(error))
        self.call("verify", "--digest", pin, success=False)
        self.reject_exact(pin, "a.md", error="link or reparse")


if __name__ == "__main__":
    unittest.main()
