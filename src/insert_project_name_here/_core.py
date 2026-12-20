"""Text transformations shared by all interfaces."""

import re


def slugify(text: str) -> str:
    """Convert a title to a lowercase ASCII slug.

    :raises ValueError: If the input contains no ASCII letters or digits.

    >>> from insert_project_name_here import slugify
    >>> slugify("A short title!")
    'a-short-title'
    """
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    if not slug:
        raise ValueError("expected at least one ASCII letter or digit")
    return slug
