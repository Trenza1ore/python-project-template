# Working in this repository

Use uv from the repository root. Run `make check` before submitting changes.
For a focused run use `uv run pytest tests/test_api.py -k slugify`.

- Put reusable behavior in the package under src/. Export supported names in
  __init__.py. Keep argument parsing and exit codes in cli.py.
- Exercise success and failure paths offline. Keep examples runnable without credentials.
- When a public contract changes, update its docstring, tests, example, and changelog together.
- Keep runtime requirements small. Group developer tools in pyproject.toml and
  update uv.lock with uv. Never edit build output or generated HTML as source.
- Report any skipped checks. Leave publishing, pushing and tagging to maintainers.
