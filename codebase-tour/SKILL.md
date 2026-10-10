---
name: codebase-tour
description: >-
  Build an evidence-based map of an unfamiliar codebase or trace how a feature
  works across files. Use when asked to explain a repository, locate the right
  place for a change, or follow a request through the code.
---

# Codebase Tour

Help the user get oriented without overwhelming them or changing files.

## Workflow

1. **Clarify the destination.** If the user asked about a specific feature, use
   that as the focus. Otherwise identify the project's purpose and likely entry
   points from its top-level files.
2. **Map the structure.** Inspect the README, package or build manifests,
   application entry points, and relevant source directories. Avoid dumping a
   full file tree when a focused map will do.
3. **Trace with evidence.** Follow imports, routes, function calls, or data flow
   from the entry point to the behavior in question. Read enough surrounding
   code to understand the important branches and dependencies.
4. **Separate facts from guesses.** Support concrete claims with file paths and,
   when available, line numbers. Call out anything that could not be confirmed.
5. **Explain the map.** Start with the short version, then show the path through
   the code in the order it runs. Define project-specific terms and mention
   relevant tests or configuration.
6. **Stop at the requested scope.** Do not edit files unless the user also asks
   for a change.

## Expected output

Give a concise explanation of what the relevant parts do, where to find them,
and how they connect. For a feature trace, include the starting point, the
important steps, and the location of the behavior or test most relevant to
future changes.
