import pytest

from insert_project_name_here import slugify


@pytest.mark.parametrize(
    ("title", "expected"),
    [("  Hello, World! ", "hello-world"), ("API_v2", "api-v2"), ("a--b", "a-b")],
)
def test_slugify(title: str, expected: str) -> None:
    assert slugify(title) == expected
    assert slugify(expected) == expected


@pytest.mark.parametrize("title", ["", "  ", "---", "🌱"])
def test_empty_slug(title: str) -> None:
    with pytest.raises(ValueError, match="ASCII"):
        slugify(title)
