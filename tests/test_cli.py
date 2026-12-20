import subprocess
import sys

import pytest

from insert_project_name_here import __version__
from insert_project_name_here.cli import main


def test_cli(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["Hello World"]) == 0
    assert capsys.readouterr().out == "hello-world\n"


def test_invalid_title(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as error:
        main(["!"])
    assert error.value.code == 2
    assert "ASCII" in capsys.readouterr().err


def test_module_version() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "insert_project_name_here", "--version"],
        capture_output=True,
        check=True,
        text=True,
    )
    assert result.stdout.strip() == __version__
