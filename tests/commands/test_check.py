"""Tests for check commands."""

import pytest
from typer.testing import CliRunner

from calc.cli import app


class TestCheckCommands:
    """Test cases for check commands."""

    def test_hello_command_default(self, cli_runner: CliRunner):
        """Test hello command with default name."""
        result = cli_runner.invoke(app, ["check", "hello"])

        assert result.exit_code == 0
        assert "Hello, World!" in result.stdout
        assert "Hello functionality - to be implemented" in result.stdout

    def test_hello_command_with_name(self, cli_runner: CliRunner):
        """Test hello command with custom name."""
        result = cli_runner.invoke(app, ["check", "hello", "--name", "Alice"])

        assert result.exit_code == 0
        assert "Hello, Alice!" in result.stdout

    def test_hello_command_formal(self, cli_runner: CliRunner):
        """Test hello command with formal greeting."""
        result = cli_runner.invoke(app, ["check", "hello", "--formal"])

        assert result.exit_code == 0
        assert "Good day, World. How do you do?" in result.stdout

    def test_goodbye_command_default(self, cli_runner: CliRunner):
        """Test goodbye command with default name."""
        result = cli_runner.invoke(app, ["check", "goodbye"])

        assert result.exit_code == 0
        assert "Goodbye, World!" in result.stdout
        assert "Goodbye functionality - to be implemented" in result.stdout

    def test_goodbye_command_with_name(self, cli_runner: CliRunner):
        """Test goodbye command with custom name."""
        result = cli_runner.invoke(app, ["check", "goodbye", "--name", "Bob"])

        assert result.exit_code == 0
        assert "Goodbye, Bob!" in result.stdout

    def test_goodbye_command_formal(self, cli_runner: CliRunner):
        """Test goodbye command with formal farewell."""
        result = cli_runner.invoke(app, ["check", "goodbye", "--formal"])

        assert result.exit_code == 0
        assert "Farewell, World. It has been a pleasure." in result.stdout
