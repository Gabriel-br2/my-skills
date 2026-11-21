# Repository instructions

## Project structure

This repository is a catalog of reusable assistant skills, not an application
package. Each top-level skill directory contains a `SKILL.md`; the root
`README.md` is the user-facing index and usage guide. `scripts/validate_skills.py`
checks the root skill metadata and README links, with its behavior covered by
`tests/test_validate_skills.py`.

The Python examples in `pythonic-codebase/examples/` mirror the complete
`Gabriel-br2/Examples` repository, excluding `.git`. That directory is generated
content: `.github/workflows/sync-python-examples.yml` runs daily or manually,
uses `scripts/sync_examples.py` to replace the mirror (including removing stale
files), then validates and scans before committing changes to `main`. Make
example-source changes in the upstream repository; local edits inside the
mirror will be overwritten.

## Build, test, and scan

There is no application build step. The repository uses Python 3.10+ and
standard-library `unittest`; CI currently runs Python 3.12.

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests
```

If `pre-commit` is installed, check configured hooks with
`pre-commit run --all-files`. The hooks exclude the generated
`pythonic-codebase/examples/` mirror.

Run one test by module and name pattern, for example:

```bash
python3 -m unittest discover -s tests \
  -p test_sync_examples.py \
  -k test_updates_and_removes_files_to_match_the_source
```

CI also runs a static SkillSpector scan. When `skillspector` is available, use
the same fail-on-findings and complete-coverage settings:

```bash
skillspector scan . --recursive --max-skills 200 --no-llm \
  --fail-on-findings --fail-on-incomplete \
  --format json --output /tmp/skillspector.json
```

## Repository conventions

- Add each skill as a top-level, lowercase kebab-case directory with a
  `SKILL.md`. Its frontmatter must have one non-empty `name` matching the
  directory and one non-empty `description`.
- Add every new skill to the table in the root `README.md`; the validator
  expects a link in the form `](./<skill-name>/SKILL.md)`.
- Skills should define when to use them and give an actionable workflow with
  relevant boundaries and expected results. Follow the existing `SKILL.md`
  style; use `scan-skill` for security-gate instructions and scan skill changes
  before reporting them as passed.
- Keep changes to `pythonic-codebase/examples/` in sync with the upstream
  `Gabriel-br2/Examples` repository. The local mirror is not the source of
  truth, and the sync replaces its contents.
