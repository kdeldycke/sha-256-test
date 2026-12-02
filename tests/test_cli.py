"""Tests of the CLI."""

from __future__ import annotations

import pytest
from click.testing import CliRunner

from sha_256_test.cli import main


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        ([], "papaya is ripe.\n"),
        (["mango"], "mango is ripe.\n"),
    ],
)
def test_ripeness(args: list[str], expected: str) -> None:
    result = CliRunner().invoke(main, args)
    assert result.exit_code == 0
    assert result.output == expected


@pytest.mark.once
def test_version() -> None:
    result = CliRunner().invoke(main, ["--version"])
    assert result.exit_code == 0
    assert result.output.startswith("sha-256-test, version ")
