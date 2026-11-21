# My Skills

A personal collection of reusable skills for AI assistants: practical workflows for software development and developer tools. Each skill is a focused set of instructions that helps an assistant handle a recurring task consistently.

Inspired by [Skillpper](https://github.com/kipperacademy/skillpper), this repository is intended to grow with the way I work. The skills here are original and can be installed individually in compatible coding agents.

## Bundled Python examples

The `pythonic-codebase` skill includes the complete tracked tree of
[Gabriel-br2/Examples](https://github.com/Gabriel-br2/Examples) in
[`pythonic-codebase/examples/`](./pythonic-codebase/examples/): every Python
example under `python/`, plus the source README and repository configuration.
Only Git metadata is excluded; this is a regular directory, not a submodule.
See the [examples guide](./pythonic-codebase/EXAMPLES.md) for details.

The [sync workflow](./.github/workflows/sync-python-examples.yml) mirrors the
upstream `main` branch daily (scheduled for 06:17 UTC), validates and scans the
repository, then commits changed files directly to this repository's `main`.
You can also run it manually from GitHub Actions.

## Skills

| Skill | What it helps with |
| --- | --- |
| [codebase-tour](./codebase-tour/SKILL.md) | Get oriented in an unfamiliar project and trace how a feature works. |
| [create-professional-repository](./create-professional-repository/SKILL.md) | Create project-specific repository documentation and contributor checks. |
| [debug-with-evidence](./debug-with-evidence/SKILL.md) | Investigate a bug methodically, make a focused fix, and verify it. |
| [generate-skill](./generate-skill/SKILL.md) | Suggest useful skill ideas, then create a focused, validated `SKILL.md`. |
| [pythonic-codebase](./pythonic-codebase/SKILL.md) | Adapt Python codebases using project constraints and the complete local Examples repository. |
| [scan-skill](./scan-skill/SKILL.md) | Security-scan a skill with SkillSpector before adding or installing it. |

## Project documents

| Document | Purpose |
| --- | --- |
| [Code of Conduct](./CODE_OF_CONDUCT.md) | Standards for respectful participation. |
| [Contributing](./CONTRIBUTING.md) | How to update skills, examples, and validation. |
| [Changelog](./CHANGELOG.md) | Unreleased repository changes. |
| [License](./LICENSE) | MIT license for the repository. |
| [Roadmap](./ROADMAP.md) | Current maintenance priorities and direction. |
| [Security](./SECURITY.md) | Private vulnerability reporting and CI security checks. |

## Use a skill

Skills use the open `SKILL.md` format. With an agent supported by the [Skills CLI](https://github.com/vercel-labs/skills), preview and install skills from this repository:

```bash
npx skills add Gabriel-br2/my-skills --list
npx skills add Gabriel-br2/my-skills
```

Choose your agent and whether the installation should be project-specific or global when prompted. To install a single skill:

```bash
npx skills add Gabriel-br2/my-skills --skill debug-with-evidence
```

Once installed, ask for the task in your own words. For example:

> Use debug-with-evidence to find why this test fails, fix the underlying bug, and run the relevant tests.

You can also clone this repository and install a skill from the local checkout:

```bash
npx skills add . --skill codebase-tour
```

## Add a skill

Create a lowercase, hyphenated directory with a `SKILL.md` file:

```text
my-new-skill/
└── SKILL.md
```

Start the file with YAML frontmatter. The `name` should match the directory, and the `description` should say both what the skill does and when to use it.

```markdown
---
name: my-new-skill
description: >-
  Explain the task this skill helps with and the situations where an assistant
  should use it.
---

# My New Skill

Give the assistant a clear, repeatable workflow and describe the expected result.
```

Keep each skill focused on a real task, make its instructions actionable, and document any tools or prerequisites it needs. Improve a skill when you find a better way to do the job.

## Automatic validation

Every push and pull request runs [the skills validation workflow](./.github/workflows/validate-skills.yml). It checks that each skill has valid basic metadata, that its `name` matches its directory, and that the README index links to every skill. It also runs the validator's unit tests and a static SkillSpector scan; the scan fails on findings or incomplete coverage and uploads its JSON report.

Run the metadata checks and unit tests locally with Python 3.10 or later:

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests
```

The example sync workflow can also be started manually with the `workflow_dispatch` action in GitHub Actions.

If SkillSpector is installed, run the same static scan locally:

```bash
skillspector scan . --recursive --max-skills 200 --no-llm \
  --fail-on-findings --fail-on-incomplete \
  --format json --output /tmp/skillspector.json
```
