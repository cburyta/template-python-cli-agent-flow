"""Tests for process commands."""

import pytest
from typer.testing import CliRunner

from calc.cli import app


class TestProcessCommands:
    """Test cases for process commands."""

    def test_calculate_average_command(self, cli_runner: CliRunner, sample_csv_path):
        """Test calculate-average command."""
        result = cli_runner.invoke(app, ["process", "calculate-average", str(sample_csv_path)])

        assert result.exit_code == 0
        assert "Average Values" in result.stdout
        assert "age" in result.stdout
        assert "salary" in result.stdout

    def test_calculate_average_with_column(self, cli_runner: CliRunner, sample_csv_path):
        """Test calculate-average command with specific column."""
        result = cli_runner.invoke(app, ["process", "calculate-average", str(sample_csv_path), "--column", "age"])

        assert result.exit_code == 0
        assert "Average Values" in result.stdout
        assert "age" in result.stdout
        assert "salary" not in result.stdout

    def test_calculate_average_with_delimiter(self, cli_runner: CliRunner, sample_csv_path):
        """Test calculate-average command with custom delimiter."""
        result = cli_runner.invoke(app, ["process", "calculate-average", str(sample_csv_path), "--delimiter", ","])

        assert result.exit_code == 0
        assert "Average Values" in result.stdout

    def test_calculate_average_with_grouping(self, cli_runner: CliRunner, sample_large_csv_path):
        """Test calculate-average command with grouping."""
        result = cli_runner.invoke(app, ["process", "calculate-average", str(sample_large_csv_path), "--by", "department"])

        assert result.exit_code == 0
        assert "Average Values Grouped by 'department'" in result.stdout
        assert "Engineering" in result.stdout
        assert "Marketing" in result.stdout
        assert "Sales" in result.stdout

    def test_calculate_average_file_not_found(self, cli_runner: CliRunner):
        """Test calculate-average command with non-existent file."""
        result = cli_runner.invoke(app, ["process", "calculate-average", "nonexistent.csv"])

        assert result.exit_code == 1
        assert "Error:" in result.stderr

    def test_calculate_average_invalid_column(self, cli_runner: CliRunner, sample_csv_path):
        """Test calculate-average command with invalid column."""
        result = cli_runner.invoke(app, ["process", "calculate-average", str(sample_csv_path), "--column", "invalid_column"])

        assert result.exit_code == 1
        assert "Error:" in result.stderr

    def test_calculate_max_command(self, cli_runner: CliRunner, sample_csv_path):
        """Test calculate-max command."""
        result = cli_runner.invoke(app, ["process", "calculate-max", str(sample_csv_path)])

        assert result.exit_code == 0
        assert "Calculating max for file:" in result.stdout
        assert str(sample_csv_path) in result.stdout
        assert "Max calculation functionality - to be implemented" in result.stdout

    def test_calculate_max_with_column(self, cli_runner: CliRunner, sample_csv_path):
        """Test calculate-max command with specific column."""
        result = cli_runner.invoke(app, ["process", "calculate-max", str(sample_csv_path), "--column", "salary"])

        assert result.exit_code == 0
        assert "Column: salary" in result.stdout
