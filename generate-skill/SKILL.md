---
name: generate-skill
description: >-
  Understand what the user needs, check whether a suitable skill already exists
  and suggest it, and only if none fits, propose ideas and create a focused,
  validated and security-scanned SKILL.md in this repository. Use when asked to
  make a skill, expand this collection, or turn a recurring development or tool
  workflow into reusable instructions.
---

# Generate a Skill

Create useful, repository-compatible skills for development and developer
tools. Do not create educational or learning skills unless the user explicitly
asks for one.

Creating a new skill is the last resort. Always understand the need first, then
look for an existing skill, and only then follow the creation protocol.

Every skill that is created, and every third-party skill that is recommended
for installation, must pass the `scan-skill` security gate (step 9 and
"Security gate" below).

## Workflow

1. **Understand the request.** Before searching or proposing anything, work out
   what the user actually wants:
   - the workflow, task, or problem they want captured;
   - when it recurs and what should trigger the skill;
   - the tools, languages, or stack involved;
   - the expected outcome.
   Restate it in one or two sentences. Ask a question only if a missing detail
   would change which skill fits or how it behaves; otherwise assume
   conservative defaults and state them.
2. **Inspect the collection.** Read the README index and the closest existing
   skills in this repository. Note overlaps, near-matches, and real gaps.
3. **Look for a ready-made skill.** Compare the request against what already
   exists, in this order:
   - skills in this repository (README index and `*/SKILL.md`);
   - skills already installed or available in the current environment, when
     visible to you;
   - well-known public skill collections, only if you can verify them. Never
     invent a skill name, link, or source. Prefer sources that publish scanned
     and signed skills (for example the NVIDIA verified catalog,
     `github.com/NVIDIA/skills`).
   Judge fit by purpose and trigger, not just by name. Classify each candidate
   as **full match**, **partial match**, or **no match**.
4. **Suggest the existing skill first.**
   - **Full match:** recommend it, explain briefly why it fits and how to use
     it, and stop. Do not create a new skill unless the user explicitly asks
     for a different or improved one.
   - **Partial match:** present it, say what it covers and what is missing, and
     let the user choose between using it as-is, extending it, or creating a
     new complementary skill.
   - **No match:** say so briefly (what you checked) and continue to step 5.
   If the candidate comes from outside this repository, say whether it was
   scanned. If it was not, offer to scan it (see "Security gate") before the
   user installs it. Do not describe a third-party skill as safe.
5. **Suggest new ideas.** Only when there is no full match, or the user chose
   to go beyond a partial one, propose two or three concise, relevant skill
   ideas, each with a short description of its distinct use. Keep suggestions
   within the user's requested scope and avoid duplicating existing skills.
6. **Handle the choice without losing the request.**
   - If the user named a specific skill or task, treat that as the skill to
     create. Ask whether to include any of the additional suggestions; if the
     user declines, create only the specifically requested skill.
   - If the user requested ideas without specifying a skill, ask which
     suggestion they want created. If they decline all suggestions, do not
     invent or create an unrelated skill; ask what workflow they want captured.
   - When the user has authorized the exact skill task, perform only that task
     and exclude optional ideas they have declined.
   - If the user declines an existing skill you suggested, proceed with
     creation without repeating the suggestion.
7. **Define the skill's contract.** Establish its name, trigger/use cases,
   boundaries, required tools, workflow, verification expectations, and
   expected output. Ask only for a missing decision that materially changes
   behavior; use clear, conservative defaults for minor details.
8. **Write the skill.** Create `<kebab-case-name>/SKILL.md` with YAML
   frontmatter containing a matching `name` and a concise `description` that
   says what the skill does and when to use it. Make the instructions specific,
   actionable, and consistent with the other skills.
9. **Security scan.** Run the security gate on the new skill directory before
   touching the README or reporting success. Follow "Security gate" below. Do
   not continue to step 10 while the gate is failing.
10. **Update and validate.** Add the skill to the README table, run
    `python3 scripts/validate_skills.py` and
    `python3 -m unittest discover -s tests`, then fix any failures caused by
    the change. If a fix modifies the skill, run the security gate again.
11. **Report the result.** State what happened:
    - if an existing skill was recommended, name it and why, and confirm that
      nothing new was created;
    - if a skill was added, state which one, the behavior it covers, the checks
      run, and the security scan result (tool, mode, score, recommendation,
      and whether coverage was complete);
    - if the scan could not run, say so plainly; never imply it passed.
    Do not claim a skill was created if the user chose only to discuss
    suggestions or to use an existing skill.

## Security gate

Delegate scanning to the `scan-skill` skill instead of repeating its steps
here. Pass it the new skill directory (or the third-party source) and act on
the verdict it returns:

- **PASS:** continue.
- **REVIEW:** show the findings to the user and continue only with their
  explicit approval; otherwise fix the skill and rescan.
- **BLOCK:** do not add or recommend the skill. Fix the cause and rescan, or
  stop and report.
- **UNSCANNED** (scanner missing, declined, or failed): stop at step 9 and
  report the skill as unscanned. Do not treat it as passed.

Rerun the scan after every edit to the skill. Never suppress findings with a
baseline or exclusions without the user's approval. If `scan-skill` is not
available in this repository, say so and stop; do not improvise a weaker
check.

## Quality bar

- Make a skill narrow enough to guide repeatable work and broad enough to be
  useful beyond one exact prompt.
- Prefer concrete steps and observable completion criteria over vague advice.
- Name important constraints, safe defaults, and failure handling explicitly.
- Reuse or link related skills instead of copying their full instructions.
- Do not add helper scripts, dependencies, or external services unless the
  workflow needs them. Every added script raises the scan risk score and the
  review burden.
- Never include hidden instructions, invisible or zero-width characters,
  obfuscated or encoded content, commands that pipe downloaded remote code
  directly into a shell, or instructions to read credentials or environment
  variables unless the user's workflow explicitly requires it and the skill
  says why.
- Keep triggers specific so the skill does not shadow built-in commands or
  other skills.
- Prefer reusing or extending an existing skill over creating a near-duplicate.
- Never fabricate the existence, name, or location of a skill.
- Never report a skill as scanned, safe, or verified unless the scan actually
  ran and passed the gate.
