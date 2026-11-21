# Bundled Python examples

`examples/` mirrors the complete tracked file tree of
[Gabriel-br2/Examples](https://github.com/Gabriel-br2/Examples), including every
Python file under `python/`, the upstream README, and repository configuration.
Only Git metadata is excluded. This is a normal directory, not a Git submodule.

The GitHub Actions workflow copies the upstream `main` branch daily, validates
and scans the result, then commits any changes directly to this repository's
`main` branch. It can also be started manually from GitHub Actions.

Use the recursively discovered files in `examples/python/` as local references.
They are teaching examples, not guaranteed production-ready code; check
compatibility with the target project's supported Python version before
adapting them.
