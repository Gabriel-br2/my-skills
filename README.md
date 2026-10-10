# My Skills

A personal collection of reusable skills for AI assistants: practical workflows for software development and developer tools. Each skill is a focused set of instructions that helps an assistant handle a recurring task consistently.

Inspired by [Skillpper](https://github.com/kipperacademy/skillpper), this repository is intended to grow with the way I work. The skills here are original and can be installed individually in compatible coding agents.

## Skills

| Skill | What it helps with |
| --- | --- |
| [codebase-tour](./codebase-tour/SKILL.md) | Get oriented in an unfamiliar project and trace how a feature works. |
| [debug-with-evidence](./debug-with-evidence/SKILL.md) | Investigate a bug methodically, make a focused fix, and verify it. |
| [generate-skill](./generate-skill/SKILL.md) | Suggest useful skill ideas, then create a focused, validated `SKILL.md`. |
| [pythonic-codebase](./pythonic-codebase/SKILL.md) | Adapt Python codebases with idiomatic patterns inspired by the Examples repository. |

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

Every push and pull request runs [the skills validation workflow](./.github/workflows/validate-skills.yml). It checks that each skill has valid basic metadata, that its `name` matches its directory, and that the README index links to every skill. The workflow also runs the validator's unit tests.

Run the same checks locally with Python 3.10 or later:

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests
```
