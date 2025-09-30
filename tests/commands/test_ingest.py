"""Tests for ingest commands."""

import pytest
from typer.testing import CliRunner

from calc.cli import app


class TestIngestCommands:
    """Test cases for ingest commands."""

    def test_read_csv_command(self, cli_runner: CliRunner, sample_csv_path):
        """Test read-csv command."""
        result = cli_runner.invoke(app, ["ingest", "read-csv", str(sample_csv_path)])

        assert result.exit_code == 0
        assert "Reading CSV file:" in result.stdout
        assert str(sample_csv_path) in result.stdout
        assert "CSV reading functionality - to be implemented" in result.stdout

    def test_read_csv_with_options(self, cli_runner: CliRunner, sample_csv_path):
        """Test read-csv command with options."""
        result = cli_runner.invoke(
            app,
            [
                "ingest", "read-csv",
                str(sample_csv_path),
                "--delimiter", ";",
                "--no-show-preview"
            ]
        )

        assert result.exit_code == 0
        assert "Delimiter: ;" in result.stdout
        assert "Show preview: False" in result.stdout

    def test_validate_csv_command(self, cli_runner: CliRunner, sample_csv_path):
        """Test validate-csv command."""
        result = cli_runner.invoke(app, ["ingest", "validate-csv", str(sample_csv_path)])

        assert result.exit_code == 0
        assert "Validating CSV file:" in result.stdout
        assert str(sample_csv_path) in result.stdout
        assert "CSV validation functionality - to be implemented" in result.stdout

    def test_validate_csv_with_strict(self, cli_runner: CliRunner, sample_csv_path):
        """Test validate-csv command with strict mode."""
        result = cli_runner.invoke(
            app,
            [
                "ingest", "validate-csv",
                str(sample_csv_path),
                "--strict"
            ]
        )

        assert result.exit_code == 0
        assert "Strict mode: True" in result.stdout
