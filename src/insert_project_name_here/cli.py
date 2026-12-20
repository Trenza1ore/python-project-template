"""Command-line adapter for the public API."""

import argparse
from collections.abc import Sequence

from . import __version__, slugify


def main(argv: Sequence[str] | None = None) -> int:
    """Parse arguments and print a slug."""
    parser = argparse.ArgumentParser(description="Turn a title into an ASCII slug.")
    parser.add_argument("--version", action="version", version=__version__)
    parser.add_argument("title")
    args = parser.parse_args(argv)
    try:
        print(slugify(args.title))
    except ValueError as exc:
        parser.error(str(exc))
    return 0
