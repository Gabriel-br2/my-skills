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
4. **Consult the complete bundled examples repository selectively.** When the
   user asks to use the examples, or when they are directly relevant, first
   discover the full local tree under `examples/`. All Python examples are
   under `examples/python/`, including its nested directories. Inspect the
   relevant files across the whole tree rather than relying on a fixed shortlist.
   The current collection includes examples for ABCs, async, configuration,
   context managers, dataclasses, decorators, descriptors, dunder methods,
   dynamic imports and plugins, enums, generators, graphs, iterators, logging,
   metaclasses, multiprocessing, paths, policy composition, and state machines.
   The repository's README, `.gitignore`, and `.pre-commit-config.yaml` are
   bundled there too.

   This is a local mirror of all tracked files from
   [Gabriel-br2/Examples](https://github.com/Gabriel-br2/Examples), excluding
   Git metadata; it is not a submodule. A scheduled workflow synchronizes the
   upstream `main` branch daily. Use the local mirror as the first reference;
   do not clone or fetch upstream just to consult it. Treat examples as
   illustrative, not authoritative production code. Check each example's
   Python-version requirements and verify patterns against the target project's
   constraints before adapting them. Preserve attribution using `EXAMPLES.md`;
   do not copy examples wholesale.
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
