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


@pytest.fixture
def sample_large_csv_path():
    """Path to the large sample CSV file."""
    from pathlib import Path

    return Path("sample_data/sample_large.csv")


@pytest.fixture
def sample_dataframe():
    """Sample DataFrame for testing CSV helper functions."""
    import pandas as pd

    return pd.DataFrame({
        "age": [25, 30, 35],
        "salary": [50000, 60000, 70000],
        "name": ["Alice", "Bob", "Charlie"]
    })
