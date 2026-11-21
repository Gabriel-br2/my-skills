#!/usr/bin/env python3
"""Mirror the complete Examples repository into the pythonic-codebase skill."""

from __future__ import annotations

import argparse
import os
import shutil
import stat
import tempfile
from pathlib import Path


def _manifest(root: Path) -> dict[str, tuple[bytes, int]]:
    """Read tracked-style file content and modes, excluding Git metadata."""
    if root.is_symlink():
        raise ValueError(f"Refusing symlink as repository root: {root}")
    if not root.exists():
        return {}
    if not root.is_dir():
        raise NotADirectoryError(f"Repository path is not a directory: {root}")

    manifest: dict[str, tuple[bytes, int]] = {}
    for current, directories, filenames in os.walk(root, followlinks=False):
        current_path = Path(current)
        directories[:] = [name for name in directories if name != ".git"]

        for name in directories:
            path = current_path / name
            if path.is_symlink():
                raise ValueError(f"Refusing symlink in repository: {path}")

        for name in filenames:
            if name == ".git":
                continue
            path = current_path / name
            if path.is_symlink():
                raise ValueError(f"Refusing symlink in repository: {path}")
            if not path.is_file():
                raise ValueError(f"Refusing non-regular file in repository: {path}")
            manifest[path.relative_to(root).as_posix()] = (
                path.read_bytes(),
                stat.S_IMODE(path.stat().st_mode),
            )

    return manifest


def sync_repository(source_root: Path, destination_root: Path) -> list[str]:
    """Mirror all source files except .git metadata; remove stale destination files."""
    source_manifest = _manifest(source_root)
    if not source_root.is_dir():
        raise NotADirectoryError(f"Example source is not a directory: {source_root}")
    destination_manifest = _manifest(destination_root)
    changed = sorted(
        path
        for path in source_manifest.keys() | destination_manifest.keys()
        if source_manifest.get(path) != destination_manifest.get(path)
    )
    if not changed:
        return []

    destination_root.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(
        prefix=".examples-sync-", dir=destination_root.parent
    ) as temporary_directory:
        temporary_root = Path(temporary_directory)
        staged_root = temporary_root / "staged"
        shutil.copytree(
            source_root,
            staged_root,
            ignore=shutil.ignore_patterns(".git"),
            symlinks=True,
        )
        if _manifest(staged_root) != source_manifest:
            raise RuntimeError("Staged Examples repository differs from its source")

        backup_root = temporary_root / "previous"
        had_destination = destination_root.exists()
        if had_destination:
            os.replace(destination_root, backup_root)
        try:
            os.replace(staged_root, destination_root)
        except OSError:
            if had_destination:
                os.replace(backup_root, destination_root)
            raise

    return changed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source", type=Path, required=True, help="upstream Examples checkout"
    )
    parser.add_argument(
        "--destination",
        type=Path,
        default=Path(__file__).resolve().parents[1]
        / "pythonic-codebase"
        / "examples",
        help="local directory to mirror",
    )
    args = parser.parse_args()

    changed = sync_repository(args.source, args.destination)
    if changed:
        print(f"Updated {len(changed)} repository file(s):")
        print("\n".join(f"- {path}" for path in changed))
    else:
        print("Bundled Examples repository is already up to date.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
