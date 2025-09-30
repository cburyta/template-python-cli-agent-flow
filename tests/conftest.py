"""Pytest configuration and fixtures for calc tests."""

import pytest
from typer.testing import CliRunner

from calc.config import Config


@pytest.fixture
def cli_runner():
    """CLI runner fixture for testing Typer commands."""
    return CliRunner()


@pytest.fixture
def test_config():
    """Test configuration fixture."""
    return Config(environment="test", log_level="INFO")


@pytest.fixture
def sample_csv_path(tmp_path):
    """Create a sample CSV file for testing."""
    csv_content = """name,age,salary
Alice,30,50000
Bob,25,45000
Charlie,35,60000"""

    csv_file = tmp_path / "sample.csv"
    csv_file.write_text(csv_content)
    return csv_file
