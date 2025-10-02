"""Tests for CSV helper utilities."""

from pathlib import Path

import pandas as pd
import pytest

from calc.utils.csv_helpers import (
    calculate_column_average,
    calculate_column_max,
    read_csv_file,
    validate_csv_structure,
)


class TestCSVHelpers:
    """Test cases for CSV helper functions."""

    def test_read_csv_file_success(self, sample_csv_path: Path):
        """Test read_csv_file successful reading."""
        result = read_csv_file(sample_csv_path)

        assert not result.empty
        assert len(result) == 3
        assert list(result.columns) == ["name", "age", "salary"]
        assert result["age"].dtype in ["int64", "float64"]
        assert result["salary"].dtype in ["int64", "float64"]

    def test_read_csv_file_not_found(self, tmp_path: Path):
        """Test read_csv_file with non-existent file."""
        non_existent_file = tmp_path / "nonexistent.csv"

        with pytest.raises(FileNotFoundError, match="CSV file not found"):
            read_csv_file(non_existent_file)

    def test_read_csv_file_empty(self, tmp_path: Path):
        """Test read_csv_file with empty file."""
        empty_file = tmp_path / "empty.csv"
        empty_file.write_text("")

        result = read_csv_file(empty_file)
        assert result.empty

    def test_validate_csv_structure_placeholder(self, sample_csv_path: Path):
        """Test validate_csv_structure placeholder implementation."""
        result = validate_csv_structure(sample_csv_path)

        assert isinstance(result, dict)
        assert "valid" in result
        assert "errors" in result
        assert "warnings" in result
        assert result["valid"] is True
        assert result["errors"] == []
        assert result["warnings"] == []

    def test_calculate_column_average_all_numeric(self, sample_dataframe):
        """Test calculate_column_average with all numeric columns."""
        result = calculate_column_average(sample_dataframe)

        assert isinstance(result, dict)
        assert "age" in result
        assert "salary" in result
        assert result["age"] == 30.0
        assert result["salary"] == 60000.0

    def test_calculate_column_average_specific_column(self, sample_dataframe):
        """Test calculate_column_average with specific column."""
        result = calculate_column_average(sample_dataframe, column="salary")

        assert isinstance(result, dict)
        assert "salary" in result
        assert "age" not in result
        assert result["salary"] == 60000.0

    def test_calculate_column_average_with_grouping(self):
        """Test calculate_column_average with grouping."""
        df = pd.DataFrame(
            {
                "age": [25, 30, 35, 28],
                "salary": [50000, 60000, 70000, 55000],
                "department": ["Engineering", "Engineering", "Sales", "Sales"],
            }
        )

        result = calculate_column_average(df, group_by="department")

        assert isinstance(result, dict)
        assert "Engineering" in result
        assert "Sales" in result
        assert result["Engineering"]["age"] == 27.5
        assert result["Engineering"]["salary"] == 55000.0
        assert result["Sales"]["age"] == 31.5
        assert result["Sales"]["salary"] == 62500.0

    def test_calculate_column_average_empty_dataframe(self):
        """Test calculate_column_average with empty DataFrame."""
        df = pd.DataFrame()

        result = calculate_column_average(df)
        assert result == {}

    def test_calculate_column_average_no_numeric_columns(self):
        """Test calculate_column_average with no numeric columns."""
        df = pd.DataFrame({"name": ["Alice", "Bob"], "department": ["Engineering", "Sales"]})

        result = calculate_column_average(df)
        assert result == {}

    def test_calculate_column_average_invalid_column(self, sample_dataframe):
        """Test calculate_column_average with invalid column name."""
        with pytest.raises(ValueError, match="Column 'invalid' not found"):
            calculate_column_average(sample_dataframe, column="invalid")

    def test_calculate_column_average_non_numeric_column(self, sample_dataframe):
        """Test calculate_column_average with non-numeric column."""
        with pytest.raises(ValueError, match="Column 'name' is not numeric"):
            calculate_column_average(sample_dataframe, column="name")

    def test_calculate_column_average_invalid_group_column(self, sample_dataframe):
        """Test calculate_column_average with invalid group column."""
        with pytest.raises(ValueError, match="Group column 'invalid' not found"):
            calculate_column_average(sample_dataframe, group_by="invalid")

    def test_calculate_column_max_placeholder(self):
        """Test calculate_column_max placeholder implementation."""
        import pandas as pd

        df = pd.DataFrame()

        result = calculate_column_max(df)
        assert isinstance(result, dict)
        assert result == {}
