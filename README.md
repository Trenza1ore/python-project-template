# Python project template

Start a Python library with a CLI, a runnable example and tested API documentation.
The sample turns a title into a URL slug. It works before you rename anything.

## Create a project

Choose **Use this template** on GitHub and clone the new repository.
Install Python 3.11+, [uv](https://docs.astral.sh/uv/) and GNU Make.
From the new checkout, choose a lowercase name like this one.

```sh
make preview NAME=orbit-tools
make init NAME=orbit-tools
make check
uv run orbit-tools "Hello World"
```

This changes the distribution and command to `orbit-tools`, the import to
`orbit_tools`, and updates tests, docs, CI and the lockfile. It removes this
introduction. It makes no commits. Setup removes its own script and Make targets.
Keep the original template checkout unmodified.

<!-- project -->
# insert-project-name-here

Convert titles to lowercase ASCII slugs in Python or at the command line.
No third-party runtime dependencies are required.

```sh
uv sync --locked
uv run insert-project-name-here "My first project!"
uv run python -m insert_project_name_here "My first project!"
```

Both commands print `my-first-project`. A title without ASCII letters or
digits produces a usage error (exit code 2).

```python
from insert_project_name_here import slugify

assert slugify("My first project!") == "my-first-project"
```

## Development

Use Python 3.11+ and uv. Run `make check` before opening a pull request.
Without Make, run the uv commands in the [Makefile](Makefile) directly.

| Command | Result |
| --- | --- |
| `make install` | Sync all locked development groups |
| `make format` | Apply Ruff fixes and formatting |
| `make lint` | Check style, formatting and strict typing |
| `make test` | Run pytest, doctests and coverage |
| `make docs` | Test examples and build docs/_build/html/index.html |
| `make build` | Create a wheel and source archive in dist/ |

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to extend the package and prepare a release.
