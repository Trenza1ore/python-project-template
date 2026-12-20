"""Public Python interface."""

from importlib.metadata import version

from ._core import slugify

__version__ = version("insert-project-name-here")
__all__ = ["__version__", "slugify"]
