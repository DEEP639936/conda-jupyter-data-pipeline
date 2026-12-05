
"""Unit tests for the data pipeline."""

import pandas as pd
import pytest

from data_pipeline.pipeline import summarize_data, transform_data, validate_columns


def sample_frame() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "order_id": [" 1001 ", "1002", "1003"],
            "product": [" Notebook ", "Pen", "Pencil"],
            "quantity": [2, 3, None],
            "unit_price": [50.0, 10.0, 5.0],
        }
    )


def test_transform_trims_text_drops_invalid_and_calculates_revenue():
    result = transform_data(sample_frame())
    assert len(result) == 2
    assert result.loc[0, "order_id"] == "1001"
    assert result.loc[0, "product"] == "Notebook"
    assert result.loc[0, "revenue"] == 100.0
    assert result.loc[1, "revenue"] == 30.0


def test_validate_columns_reports_missing_column():
    with pytest.raises(ValueError, match="Missing required columns"):
        validate_columns(pd.DataFrame({"order_id": ["1"]}))


def test_summary_returns_expected_metrics():
    result = transform_data(sample_frame())
    assert summarize_data(result) == {
        "rows": 2,
        "total_revenue": 130.0,
        "unique_products": 2,
    }
