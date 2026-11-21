# Contributing

Contributions should improve a repeatable assistant workflow, its documentation,
or the repository's validation and synchronization tools.

## Skills

Each skill lives in a top-level, lowercase kebab-case directory containing a
`SKILL.md`. Its frontmatter must include a non-empty `name` matching the
directory and a non-empty `description`. Add every new skill to the table in
`README.md`.

Keep skills focused, actionable, and explicit about their trigger, boundaries,
workflow, and expected result. Run the static SkillSpector scan for skill
changes. Do not hide findings with baselines or exclusions without maintainer
approval.

## Bundled Python examples

`pythonic-codebase/examples/` is generated from the complete
`Gabriel-br2/Examples` repository. Do not edit the mirror directly: changes
there are replaced by the sync workflow. Make source changes in that
repository; the mirror is synchronized daily or through a manual workflow run.

## Checks

Use Python 3.10 or later:

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests
```

Run a focused test while iterating:

```bash
python3 -m unittest discover -s tests \
  -p test_sync_examples.py \
  -k test_updates_and_removes_files_to_match_the_source
```

If `pre-commit` is installed, install and run the configured hooks:

```bash
pre-commit install
pre-commit run --all-files
```

The CI security scan uses static analysis and requires complete coverage with no
findings:

```bash
skillspector scan . --recursive --max-skills 200 --no-llm \
  --fail-on-findings --fail-on-incomplete \
  --format json --output /tmp/skillspector.json
```

## Pull requests

Describe the affected skill or tooling, summarize behavior changes, and report
the validation and scan commands run. Follow the
[Code of Conduct](CODE_OF_CONDUCT.md).
