"""Data processing commands."""

import logging
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.table import Table

from calc.utils.csv_helpers import calculate_column_average, read_csv_file

app = typer.Typer(no_args_is_help=True)


@app.command(name="calculate-average")
def calculate_average(
    file_path: Path = typer.Argument(..., help="Path to the CSV file"),
    column: Optional[str] = typer.Option(None, help="Specific column to calculate average for"),
    by: Optional[str] = typer.Option(None, help="Group results by this column"),
    delimiter: str = typer.Option(",", help="CSV delimiter"),
):
    """Calculate average of numeric columns in CSV data."""
    console = Console()

    try:
        logging.info(f"Calculate average command for file: {file_path}")

        # Read CSV file
        df = read_csv_file(file_path, delimiter)

        if df.empty:
            typer.echo("Warning: CSV file is empty", err=True)
            raise typer.Exit(1)

        # Calculate averages
        results = calculate_column_average(df, column, by)

        if not results:
            typer.echo("No numeric columns found in the CSV file", err=True)
            raise typer.Exit(1)

        # Display results in Rich table
        if by:
            # Grouped results
            table = Table(title=f"Average Values Grouped by '{by}'")
            table.add_column(by, style="cyan", no_wrap=True)

            # Get all numeric columns from first group
            first_group = next(iter(results.values()))
            for col_name in first_group.keys():
                table.add_column(f"Avg {col_name}", style="magenta", justify="right")

            # Add rows for each group
            for group_value, averages in results.items():
                row = [group_value]
                for col_name in first_group.keys():
                    row.append(f"{averages[col_name]:.2f}")
                table.add_row(*row)
        else:
            # Overall averages
            table = Table(title="Average Values")
            table.add_column("Column", style="cyan", no_wrap=True)
            table.add_column("Average", style="magenta", justify="right")

            for col_name, avg_value in results.items():
                table.add_row(col_name, f"{avg_value:.2f}")

        console.print(table)

    except FileNotFoundError as e:
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(1)
    except ValueError as e:
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(1)
    except Exception as e:
        logging.error(f"Unexpected error in calculate_average: {e}")
        typer.echo(f"Unexpected error: {e}", err=True)
        raise typer.Exit(1)


@app.command(name="calculate-max")
def calculate_max(
    file_path: Path = typer.Argument(..., help="Path to the CSV file"),
    column: Optional[str] = typer.Option(None, help="Specific column to calculate max for"),
    delimiter: str = typer.Option(",", help="CSV delimiter"),
):
    """Calculate maximum value of numeric columns in CSV data."""
    logging.info("Calculate max command - to be created")
    typer.echo(f"Calculating max for file: {file_path}")
    typer.echo(f"Column: {column or 'all numeric columns'}")
    typer.echo(f"Delimiter: {delimiter}")
    typer.echo("Max calculation functionality - to be implemented")
