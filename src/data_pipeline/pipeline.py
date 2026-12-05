
"""Small, testable CSV cleaning and feature-generation pipeline."""

from __future__ import annotations

import logging
from pathlib import Path

import pandas as pd

LOGGER = logging.getLogger(__name__)
REQUIRED_COLUMNS = {"order_id", "product", "quantity", "unit_price"}


def load_data(input_path: str | Path) -> pd.DataFrame:
    """Load a CSV file and fail with a clear error if it is missing or empty."""
    path = Path(input_path)
    if not path.is_file():
        raise FileNotFoundError(f"Input CSV was not found: {path}")
    frame = pd.read_csv(path)
    if frame.empty:
        raise ValueError(f"Input CSV contains no rows: {path}")
    LOGGER.info("Loaded %s rows from %s", len(frame), path)
    return frame


def validate_columns(frame: pd.DataFrame) -> None:
    """Ensure all columns required by the pipeline are present."""
    missing = REQUIRED_COLUMNS.difference(frame.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")


def transform_data(frame: pd.DataFrame) -> pd.DataFrame:
    """Clean required fields, drop invalid records, and calculate revenue."""
    validate_columns(frame)
    cleaned = frame.copy()

    cleaned["order_id"] = cleaned["order_id"].astype("string").str.strip()
    cleaned["product"] = cleaned["product"].astype("string").str.strip()
    cleaned["quantity"] = pd.to_numeric(cleaned["quantity"], errors="coerce")
    cleaned["unit_price"] = pd.to_numeric(cleaned["unit_price"], errors="coerce")

    before = len(cleaned)
    cleaned = cleaned.dropna(subset=["order_id", "product", "quantity", "unit_price"])
    cleaned = cleaned[
        (cleaned["order_id"] != "")
        & (cleaned["product"] != "")
        & (cleaned["quantity"] > 0)
        & (cleaned["unit_price"] >= 0)
    ].copy()

    cleaned["quantity"] = cleaned["quantity"].astype(int)
    cleaned["revenue"] = (cleaned["quantity"] * cleaned["unit_price"]).round(2)
    cleaned = cleaned.reset_index(drop=True)
    LOGGER.info("Removed %s invalid rows; %s rows remain", before - len(cleaned), len(cleaned))
    return cleaned


def summarize_data(frame: pd.DataFrame) -> dict[str, int | float]:
    """Return basic metrics for a transformed sales dataset."""
    if frame.empty:
        return {"rows": 0, "total_revenue": 0.0, "unique_products": 0}
    return {
        "rows": int(len(frame)),
        "total_revenue": round(float(frame["revenue"].sum()), 2),
        "unique_products": int(frame["product"].nunique()),
    }


def run_pipeline(input_path: str | Path, output_path: str | Path) -> tuple[pd.DataFrame, dict]:
    """Load, clean, summarize, and persist the processed dataset."""
    raw = load_data(input_path)
    cleaned = transform_data(raw)
    if cleaned.empty:
        raise ValueError("No valid records remain after cleaning; output was not written.")

    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(destination, index=False)
    summary = summarize_data(cleaned)
    LOGGER.info("Saved %s cleaned rows to %s", len(cleaned), destination)
    return cleaned, summary
