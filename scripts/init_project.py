"""Customize one fresh checkout using only the Python standard library."""

import argparse
import keyword
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = [
    "pyproject.toml",
    "Makefile",
    "README.md",
    "docs/conf.py",
    "docs/index.rst",
    "examples/quickstart.py",
    "tests/test_api.py",
    "tests/test_cli.py",
    "src/insert_project_name_here/__init__.py",
    "src/insert_project_name_here/__main__.py",
    "src/insert_project_name_here/_core.py",
    ".github/workflows/ci.yml",
]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="lowercase distribution name, e.g. orbit-tools")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    name = args.name
    module = name.replace("-", "_")
    if (
        not re.fullmatch(r"[a-z][a-z0-9]*(-[a-z0-9]+)*", name)
        or keyword.iskeyword(module)
        or module in sys.stdlib_module_names
        or module
        in {"insert_project_name_here", "pytest", "sphinx", "mypy", "ruff", "uv", "setuptools"}
    ):
        parser.error("choose a distinct lowercase name such as orbit-tools")
    source = ROOT / "src/insert_project_name_here"
    target = source.with_name(module)
    if not source.is_dir() or target.exists():
        parser.error("run only on a fresh template copy")
    originals = {ROOT / f: (ROOT / f).read_bytes() for f in FILES}
    lock = ROOT / "uv.lock"
    old_lock = lock.read_bytes()
    print(f"Rename {source.relative_to(ROOT)} to src/{module}")
    for path, data in originals.items():
        if b"insert-project-name-here" in data or b"insert_project_name_here" in data:
            print(f"Update {path.relative_to(ROOT)}")
    print("Refresh uv.lock and remove scripts/init_project.py and setup targets")
    if args.dry_run:
        return
    try:
        for path, data in originals.items():
            text = (
                data.decode()
                .replace("insert-project-name-here", name)
                .replace("insert_project_name_here", module)
            )
            if path.name == "README.md":
                text = text.split("<!-- project -->", 1)[1].lstrip()
            if path.name == "Makefile":
                text = text.split("# Template setup", 1)[0].rstrip() + "\n"
            path.write_bytes(text.encode())
        source.rename(target)
        subprocess.run(["uv", "lock"], cwd=ROOT, check=True)
    except (OSError, subprocess.CalledProcessError):
        if not source.exists() and target.exists():
            target.rename(source)
        for path, data in originals.items():
            path.write_bytes(data)
        lock.write_bytes(old_lock)
        raise
    Path(__file__).unlink()
    print(f"Created {name} in src/{module}. Run make check, then review git diff.")


if __name__ == "__main__":
    main()
