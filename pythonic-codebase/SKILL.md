---
name: pythonic-codebase
description: >-
  Refactor, extend, or standardize a Python codebase using idiomatic patterns
  that fit its architecture and supported Python version. Use when asked to
  make a project more Pythonic or adapt ideas from Gabriel-br2/Examples.
---

# Pythonic Codebase

Improve Python code in the context of the existing project. Favor readable,
testable, maintainable Python over pattern collecting or a wholesale rewrite.

## Workflow

1. **Bound the change.** Determine whether the user wants a review, a targeted
   refactor, or a broader adaptation. For broad changes, inspect the project and
   propose a small sequence of independently verifiable steps before editing.
2. **Understand the project.** Read its README, Python version declaration,
   dependency and tool configuration, package layout, tests, and affected code.
   Check the working tree and preserve existing user changes.
3. **Establish constraints and baseline.** Identify supported Python versions,
   public APIs, runtime or hardware constraints, and current test/lint/type
   checks. Run the most relevant baseline checks when practical. Do not
   introduce syntax or dependencies unsupported by the project.
4. **Consult references selectively.** When the user asks to use the examples,
   or when they are directly relevant, inspect the current reference files in
   [Gabriel-br2/Examples](https://github.com/Gabriel-br2/Examples):
   - `python/dataclasses_teste.py` for dataclass-based state and safe defaults.
   - `python/policies_pattern.py` for composing independent policy functions.
   - `python/state_machine.py` for explicit states, events, and transitions.
   - `python/context/class.py` for resource lifetime management.
   - `python/decorators/retry.py` for decorator structure and `functools.wraps`.
   - `.pre-commit-config.yaml` for formatting, import sorting, upgrade checks,
     and type-checking examples.

   Treat these as illustrative examples, not authoritative production code.
   Verify the current file and Python compatibility before reusing an idea.
   Preserve attribution by linking to the repository; do not copy large blocks.
5. **Choose patterns only when they solve a concrete problem.**
   - Use dataclasses for data-oriented objects; prefer `default_factory` for
     mutable defaults and validate invariants at a clear boundary.
   - Use enums and explicit transition tables for genuine state machines;
     make invalid transitions explicit and test them.
   - Compose small policy functions when a sequence of independent rules needs
     reuse or ordering; keep side effects and failure behavior explicit.
   - Manage resources with `with` or `contextlib`; release resources reliably
     and do not suppress exceptions unless that behavior is deliberate,
     documented, and tested.
   - Preserve wrapped function metadata with `functools.wraps`. Add retries
     only for known transient failures, with bounded attempts and attention to
     idempotency.
   - Use async, generators, plugins, descriptors, or metaclasses only when the
     problem benefits from them; prefer simpler built-in language features
     otherwise.
6. **Make focused changes.** Follow local naming, typing, packaging, and test
   conventions. Keep public interfaces stable unless the user requested a
   change. Avoid mass reformatting, unrelated cleanup, or replacing working
   designs just to impose a pattern.
7. **Verify behavior.** Add or update focused tests for changed behavior, run
   relevant tests and configured checks, and report anything that could not be
   run. For hardware-facing code, do not claim physical safety from unit tests;
   call out simulation and deployment validation separately.
8. **Summarize the adaptation.** Explain the key design choices, affected files,
   compatibility implications, and validation results.

## Guardrails

- Keep the user in control of large or API-breaking migrations.
- Do not treat a pattern's presence in an example as proof that it is correct
  for this project.
- Do not introduce a dependency or raise the minimum Python version without
  explicit need and clear disclosure.
- Preserve behavior unless the requested refactor explicitly changes it.
