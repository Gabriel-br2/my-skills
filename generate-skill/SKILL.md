---
name: generate-skill
description: >-
  Propose useful AI-agent skill ideas and create a focused, validated SKILL.md
  in this repository. Use when asked to make a skill, expand this collection,
  or turn a recurring development or tool workflow into reusable instructions.
---

# Generate a Skill

Create useful, repository-compatible skills for development and developer
tools. Do not create educational or learning skills unless the user explicitly
asks for one.

## Workflow

1. **Inspect the collection.** Read the README index and the closest existing
   skills. Identify gaps and avoid duplicating an existing skill's purpose.
2. **Suggest first.** Before creating files, propose two or three concise,
   relevant skill ideas, each with a short description of its distinct use.
   Keep suggestions within the user's requested scope.
3. **Handle the choice without losing the request.**
   - If the user named a specific skill or task, treat that as the skill to
     create. Ask whether to include any of the additional suggestions; if the
     user declines, create only the specifically requested skill.
   - If the user requested ideas without specifying a skill, ask which
     suggestion they want created. If they decline all suggestions, do not
     invent or create an unrelated skill; ask what workflow they want captured.
   - If the request already authorizes a particular skill and the user has
     already declined extra ideas, proceed without asking again.
4. **Define the skill's contract.** Establish its name, trigger/use cases,
   boundaries, required tools, workflow, verification expectations, and
   expected output. Ask only for a missing decision that materially changes
   behavior; use clear, conservative defaults for minor details.
5. **Write the skill.** Create `<kebab-case-name>/SKILL.md` with YAML
   frontmatter containing a matching `name` and a concise `description` that
   says what the skill does and when to use it. Make the instructions specific,
   actionable, and consistent with the other skills.
6. **Update and validate.** Add the skill to the README table, run
   `python3 scripts/validate_skills.py` and
   `python3 -m unittest discover -s tests`, then fix any failures caused by the
   change.
7. **Report the result.** State which skill was added, the behavior it covers,
   and the checks run. Do not claim a skill was created if the user chose only
   to discuss suggestions.

## Quality bar

- Make a skill narrow enough to guide repeatable work and broad enough to be
  useful beyond one exact prompt.
- Prefer concrete steps and observable completion criteria over vague advice.
- Name important constraints, safe defaults, and failure handling explicitly.
- Reuse or link related skills instead of copying their full instructions.
- Do not add helper scripts, dependencies, or external services unless the
  workflow needs them.
