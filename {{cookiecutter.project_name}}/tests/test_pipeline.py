"""Tests for the shared pipeline and the CLI entry point."""

import pytest

from {{ cookiecutter.package_name }}.main import main
from {{ cookiecutter.package_name }}.pipeline import Summary, summarize


def test_summarize() -> None:
    expected = Summary(count=3, minimum=1.0, maximum=3.0, mean=2.0)
    assert summarize([2.0, 1.0, 3.0]) == expected


def test_summarize_rejects_empty_input() -> None:
    with pytest.raises(ValueError, match="must not be empty"):
        summarize([])


def test_main_check(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--check"]) == 0
    assert capsys.readouterr().out.startswith("ok:")
