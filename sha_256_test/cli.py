"""A CLI that tells whether a fruit is ripe."""

from __future__ import annotations

import click

from sha_256_test import __version__


@click.command(name="sha-256-test")
@click.version_option(version=__version__, prog_name="sha-256-test")
@click.argument("fruit", default="papaya")
def main(fruit: str) -> None:
    """Tell whether FRUIT is ripe."""
    click.echo(f"{fruit} is ripe.")
