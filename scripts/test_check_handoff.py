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

    def call(self, mode, *args, success=True, root=None, manifest=None):
        result = subprocess.run(
            [sys.executable, "-I", "-B", "-S", SCRIPT, mode, root or self.root,
             manifest or self.manifest, *args], check=False, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0 if success else 2, result.stderr)
        return result.stdout.strip()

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

    def test_directory_alias(self):
        alias = self.base / "alias"
        pin = self.call("freeze", "a.md")
        if os.name == "nt":
            import _winapi
            _winapi.CreateJunction(str(self.root), str(alias))
        else:
            alias.symlink_to(self.root)
        self.call("verify", "--digest", pin, root=alias, success=False)
        self.call("freeze", "a.md", manifest=alias / "new.json", success=False)
        self.assertFalse((self.root / "new.json").exists())

    def test_file_symlink(self):
        pin = self.call("freeze", "a.md")
        plain = self.base / "plain"
        self.file.rename(plain)
        try:
            self.file.symlink_to(plain)
        except OSError as error:
            self.skipTest(str(error))
        self.call("verify", "--digest", pin, success=False)


if __name__ == "__main__":
    unittest.main()
