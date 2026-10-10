#!/usr/bin/env python3
"""Validate root-level skill metadata and README index links."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


SKILL_NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", re.DOTALL)


def validate_skill(skill_file: Path) -> list[str]:
    """Return metadata validation errors for one SKILL.md file."""
    errors: list[str] = []
    folder_name = skill_file.parent.name
    text = skill_file.read_text(encoding="utf-8")
    match = FRONTMATTER.match(text)

    if not match:
        return [f"{skill_file}: missing or unclosed YAML frontmatter"]

    lines = match.group(1).splitlines()
    names = [line.partition(":")[2].strip() for line in lines if line.startswith("name:")]
    descriptions = [
        line.partition(":")[2].strip()
        for line in lines
        if line.startswith("description:")
    ]

    if len(names) != 1 or not names[0]:
        errors.append(f"{skill_file}: expected exactly one non-empty 'name' field")
    elif not SKILL_NAME.fullmatch(names[0]):
        errors.append(f"{skill_file}: name must be lowercase kebab-case")
    elif names[0] != folder_name:
        errors.append(
            f"{skill_file}: name '{names[0]}' must match directory '{folder_name}'"
        )

    if len(descriptions) != 1:
        errors.append(
            f"{skill_file}: expected exactly one non-empty 'description' field"
        )
    else:
        description = descriptions[0]
        if description in {">", ">-", "|", "|-"}:
            index = next(
                i for i, line in enumerate(lines) if line.startswith("description:")
            )
            has_content = any(
                line.strip() and (line.startswith(" ") or line.startswith("\t"))
                for line in lines[index + 1 :]
            )
            if not has_content:
                errors.append(f"{skill_file}: description block must not be empty")
        elif not description:
            errors.append(f"{skill_file}: description must not be empty")

    return errors


def validate_repository(root: Path) -> list[str]:
    """Return repository validation errors for skill files and README links."""
    errors: list[str] = []
    skill_files = sorted(root.glob("*/SKILL.md"))
    readme = root / "README.md"

    if not skill_files:
        return ["No root-level */SKILL.md files found"]
    if not readme.is_file():
        return ["README.md is missing"]

    readme_text = readme.read_text(encoding="utf-8")
    for skill_file in skill_files:
        errors.extend(validate_skill(skill_file))
        relative_path = skill_file.relative_to(root).as_posix()
        expected_link = f"](./{relative_path})"
        if expected_link not in readme_text:
            errors.append(f"{relative_path}: missing README index link ({expected_link})")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="repository root to validate (default: parent of scripts/)",
    )
    args = parser.parse_args()

    errors = validate_repository(args.root.resolve())
    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors), file=sys.stderr)
        return 1

    print("All skills have valid metadata and README index links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
