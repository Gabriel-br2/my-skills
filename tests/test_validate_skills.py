from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.validate_skills import validate_repository


class ValidateRepositoryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        (self.root / "README.md").write_text(
            "[example](./example-skill/SKILL.md)\n", encoding="utf-8"
        )
        skill_dir = self.root / "example-skill"
        skill_dir.mkdir()
        (skill_dir / "SKILL.md").write_text(
            "---\n"
            "name: example-skill\n"
            "description: >-\n"
            "  A skill used by a validator test.\n"
            "---\n"
            "\n# Example\n",
            encoding="utf-8",
        )

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_accepts_valid_metadata_and_index_link(self) -> None:
        self.assertEqual(validate_repository(self.root), [])

    def test_rejects_name_that_does_not_match_directory(self) -> None:
        skill_file = self.root / "example-skill" / "SKILL.md"
        skill_file.write_text(
            skill_file.read_text(encoding="utf-8").replace(
                "name: example-skill", "name: another-skill"
            ),
            encoding="utf-8",
        )

        errors = validate_repository(self.root)

        self.assertTrue(any("must match directory" in error for error in errors))

    def test_rejects_missing_description(self) -> None:
        skill_file = self.root / "example-skill" / "SKILL.md"
        skill_file.write_text(
            "---\nname: example-skill\n---\n# Example\n", encoding="utf-8"
        )

        errors = validate_repository(self.root)

        self.assertTrue(any("description" in error for error in errors))

    def test_rejects_missing_readme_index_link(self) -> None:
        (self.root / "README.md").write_text("# Skills\n", encoding="utf-8")

        errors = validate_repository(self.root)

        self.assertTrue(any("missing README index link" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
