"""Main CLI entry point for calc."""

import logging
from typing import Optional

import typer

from .config import Config, LogLevel
from .commands.ingest import app as ingest_app
from .commands.check import app as check_app
from .commands.process import app as process_app

app_config = Config()

app = typer.Typer(name="calc", no_args_is_help=True)
app.add_typer(ingest_app, name="ingest", help="CSV ingestion commands")
app.add_typer(check_app, name="check", help="Basic check commands")
app.add_typer(process_app, name="process", help="Data processing commands")


@app.callback(invoke_without_command=True)
def main(ctx: typer.Context, log_level: Optional[LogLevel] = None):
    """Calc - A sample CLI application template for CSV processing."""
    env_log_level = app_config.log_level

    logging.basicConfig(
        format="%(asctime)s %(levelname)-s {%(filename)s:%(lineno)d} %(message)s",
        level=str(log_level or env_log_level.value),
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    ctx.ensure_object(dict)


@app.command()
def info():
    """Print application information."""
    typer.echo("Calc - CLI Template")
    typer.echo(f"Environment: {app_config.environment}")
    typer.echo(f"Log Level: {app_config.log_level}")
