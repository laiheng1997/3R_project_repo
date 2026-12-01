
"""CLI script for the threer package."""

import click

from threer.threer import add, hello_world


@click.group()
@click.version_option()
def threer_cli():
    """Command-line interface for the threer package."""


@threer_cli.command(name="hello")
@click.option(
    "--message",
    prompt="message",
    help="Type a message to say",
)
def hello_cli(message):
    """Say Hello World."""
    click.echo(hello_world(message))


@threer_cli.command(name="add")
@click.option(
    "--number",
    type=int,
    prompt="number",
    help="Type a number to add one",
)
def add_cli(number):
    """Add one to the given number."""
    click.echo(add(number))
