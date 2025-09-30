"""Basic check commands."""

import logging

import typer

app = typer.Typer(no_args_is_help=True)


@app.command()
def hello(
    name: str = typer.Option("World", help="Name to greet"),
    formal: bool = typer.Option(False, help="Use formal greeting"),
):
    """Print a hello message."""
    logging.info("Hello command - to be created")

    if formal:
        typer.echo(f"Good day, {name}. How do you do?")
    else:
        typer.echo(f"Hello, {name}!")

    typer.echo("Hello functionality - to be implemented")


@app.command()
def goodbye(
    name: str = typer.Option("World", help="Name to say goodbye to"),
    formal: bool = typer.Option(False, help="Use formal farewell"),
):
    """Print a goodbye message."""
    logging.info("Goodbye command - to be created")

    if formal:
        typer.echo(f"Farewell, {name}. It has been a pleasure.")
    else:
        typer.echo(f"Goodbye, {name}!")

    typer.echo("Goodbye functionality - to be implemented")
