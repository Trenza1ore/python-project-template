# Contributing

## Follow a change from Python to the command line

Start in `src/`. The public import in `__init__.py` exposes the function
implemented in `_core.py`. The CLI calls it and turns validation errors into
usage messages. The module entry point delegates to the same CLI.

For example, to change how consecutive separators are handled, first add a
case to `tests/test_api.py`. Change the transformation once, then use
`tests/test_cli.py` to check the printed output and exit code. Keep network
services out of unit tests. Pass test doubles to future integrations.

## Local workflow

1. Run `make install`. Use `uv add` for runtime dependencies and
   `uv add --group test` for test tools. Commit the manifest and lock together.
2. Run `make format`, review the diff and run `make check`. CI runs the same
   checks across Python 3.11 through 3.14 on Linux.
3. Review the example in `examples/quickstart.py`. Sphinx includes this file
   directly and tests the example in the public docstring.
4. Document user-visible changes under Unreleased in the changelog.

## Preparing a distribution

Choose a license, fill in project metadata and confirm the distribution name
before publishing. Update the version in pyproject.toml, run `uv lock` and move
the changelog entries under the new version. Run `make check` and `make build`
in a clean checkout. Install the wheel in a fresh environment and verify the
CLI version and public imports. CI repeats this smoke test. No target pushes
commits, creates tags or uploads packages.
