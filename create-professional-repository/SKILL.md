---
name: create-professional-repository
description: >-
  Bootstrap a new repository or add project-specific documentation and
  pre-commit checks to an existing one. Use when asked to create professional
  repository files such as README, CONTRIBUTING, LICENSE, SECURITY, ROADMAP,
  CHANGELOG, Copilot instructions, or pre-commit configuration.
---

# Create a Professional Repository

Set up repository documentation and contributor checks from the project's
actual structure and workflow. Keep the result useful for this project rather
than applying a generic template.

## Workflow

1. **Understand the target.** Determine whether the repository is new or
   established, what it builds or documents, who contributes, and which host
   and branch workflow it uses. Restate the intended file set and ask only
   about decisions that materially affect the result.
2. **Inspect before editing.** Review the worktree and repository tree, then
   read existing READMEs, contribution or security policies, manifests, tests,
   CI workflows, and assistant instructions. Check for existing files before
   creating any; preserve unrelated and uncommitted work.
3. **Agree on scope and legal choices.** List the requested files and separate
   optional recommendations. Ask before adding optional items the user has not
   approved. For `LICENSE`, confirm the license identifier, copyright holder,
   and scope; explain that the choice applies to repository content as a whole
   unless the user states otherwise. Do not choose a license on the user's
   behalf.
4. **Write factual, connected documents.**
   - Make the README describe the repository, its entry points, verified
     commands, and links to the policies that are actually present.
   - Base CONTRIBUTING instructions on the real test, lint, formatting, and
     review workflows.
   - Keep the Code of Conduct specific and original, or use an adopted
     standard only when the user requests it.
   - In SECURITY, provide only reporting channels that exist or are confirmed;
     do not invent an email address or claim private reporting is enabled.
   - Keep ROADMAP priorities grounded in current goals and distinguish them
     from release commitments. Put only confirmed changes in CHANGELOG.
   - Write Copilot instructions from observed architecture, commands, and
     repository-specific conventions; avoid generic advice and duplicated
     README text.
5. **Configure pre-commit for the actual stack.** Select pinned hooks that
   cover real repository files and checks. Exclude generated, vendored, or
   mirrored content when hooks could rewrite it. Avoid adding redundant tools
   or unrelated dependencies. Document how contributors install and run the
   hooks.
6. **Preserve existing documents.** If a requested file already exists,
   propose a focused update and integrate its useful content instead of
   replacing it wholesale. Keep cross-links, file names, commands, and policy
   statements consistent across the README and documents.
7. **Validate the result.** Run the repository's existing checks and at least
   one documented focused test when available. Validate Markdown links and
   YAML/pre-commit configuration with the project's available tools. Run the
   configured hooks if installed; report checks that could not be run.
8. **Summarize.** List the files added or updated, important decisions still
   awaiting the user, and the checks run.

## Guardrails

- Treat an existing repository as the source of truth; do not fabricate
  commands, CI behavior, supported versions, contact details, release history,
  or roadmap commitments.
- Keep generated files and mirrored directories tied to their documented
  source of truth. Make source changes there rather than editing a disposable
  mirror.
- Ask for confirmation before setting licensing terms, adding optional
  services, or changing repository behavior such as direct pushes.
- Keep documentation proportionate to the project's size and contributor
  model. Add issue templates, governance processes, or release automation only
  when the user approves them and the project benefits from them.
- Do not replace existing legal or security policies without reviewing their
  current terms and obtaining the user's approval.
