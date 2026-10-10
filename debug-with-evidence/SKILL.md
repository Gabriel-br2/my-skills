---
name: debug-with-evidence
description: >-
  Investigate software bugs from observable evidence, find the underlying
  cause, and verify a focused fix. Use when code behaves unexpectedly, a test
  fails, or an error needs diagnosis.
---

# Debug With Evidence

Fix the cause of the problem, not just its visible symptom. Keep the user
informed when the evidence changes the diagnosis.

## Workflow

1. **Establish the failure.** Read the report, error, and relevant tests. Find
   the smallest reproducible case, or state clearly when the issue cannot yet
   be reproduced.
2. **Inspect before changing.** Trace the failing behavior through the code and
   check recent changes or existing conventions when useful. Form a small number
   of plausible causes and test them against the available evidence.
3. **Pinpoint the cause.** Identify the specific condition, data flow, or
   assumption that produces the failure. Do not make unrelated cleanup or
   speculative edits.
4. **Make the smallest complete fix.** Preserve established behavior and add a
   focused regression test when the repository's test setup makes that
   practical.
5. **Verify the actual requirement.** Run the narrowest relevant test or check.
   If it fails, use the new output to continue diagnosing rather than declaring
   success. Report commands that could not be run and why.
6. **Summarize clearly.** State the root cause, what changed, and the verification
   result. Mention meaningful limitations or remaining uncertainty.

## Guardrails

- Do not claim a root cause based only on a plausible theory.
- Do not hide failing checks or silently treat missing tools as passing.
- Avoid broad exception handling, success-shaped fallbacks, and tests that only
  restate implementation details.
- Respect existing uncommitted work; never discard changes unrelated to the
  bug.
