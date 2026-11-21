from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.sync_examples import sync_repository


class SyncExamplesTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.source = self.root / "source"
        self.destination = self.root / "destination"
        self._write_source(".gitignore", "*.pyc\n")
        self._write_source("README.md", "# Examples\n")
        self._write_source("python/context/class.py", "class Example: ...\n")
        self._write_source("python/plugins/sample.py", "VALUE = 1\n")
        self._write_source(".git/config", "git metadata is not copied\n")

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def _write_source(self, relative_path: str, content: str) -> None:
        path = self.source / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def test_mirrors_all_files_including_hidden_and_nested_files(self) -> None:
        changed = sync_repository(self.source, self.destination)

        self.assertEqual(
            [
                ".gitignore",
                "README.md",
                "python/context/class.py",
                "python/plugins/sample.py",
            ],
            changed,
        )
        self.assertEqual(
            "*.pyc\n",
            (self.destination / ".gitignore").read_text(encoding="utf-8"),
        )
        self.assertEqual(
            "class Example: ...\n",
            (self.destination / "python/context/class.py").read_text(
                encoding="utf-8"
            ),
        )
        self.assertFalse((self.destination / ".git").exists())
        self.assertEqual([], sync_repository(self.source, self.destination))

    def test_updates_and_removes_files_to_match_the_source(self) -> None:
        sync_repository(self.source, self.destination)
        (self.destination / "stale.txt").write_text("stale\n", encoding="utf-8")
        self._write_source("python/plugins/sample.py", "VALUE = 2\n")
        (self.source / "python/context/class.py").unlink()
        self._write_source("python/new_example.py", "VALUE = 3\n")

        changed = sync_repository(self.source, self.destination)

        self.assertEqual(
            [
                "python/context/class.py",
                "python/new_example.py",
                "python/plugins/sample.py",
                "stale.txt",
            ],
            changed,
        )
        self.assertFalse((self.destination / "stale.txt").exists())
        self.assertFalse((self.destination / "python/context/class.py").exists())
        self.assertEqual(
            "VALUE = 2\n",
            (self.destination / "python/plugins/sample.py").read_text(
                encoding="utf-8"
            ),
        )

    def test_refuses_source_symlink_before_changing_destination(self) -> None:
        self._write_source("python/plugins/link.py", "external\n")
        source_file = self.source / "python/plugins/link.py"
        external = self.root / "external.py"
        external.write_text("external\n", encoding="utf-8")
        source_file.unlink()
        source_file.symlink_to(external)

        with self.assertRaisesRegex(ValueError, "Refusing symlink"):
            sync_repository(self.source, self.destination)

        self.assertFalse(self.destination.exists())

    def test_refuses_symlink_destination(self) -> None:
        external = self.root / "external"
        external.mkdir()
        self.destination.symlink_to(external, target_is_directory=True)

        with self.assertRaisesRegex(ValueError, "Refusing symlink"):
            sync_repository(self.source, self.destination)

        self.assertEqual([], list(external.iterdir()))


if __name__ == "__main__":
    unittest.main()
