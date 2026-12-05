
"""Command-line interface for the sample data pipeline."""

from __future__ import annotations

import argparse
import logging

from data_pipeline.pipeline import run_pipeline


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Clean a sales CSV and calculate revenue.")
    parser.add_argument("--input", required=True, help="Path to the raw input CSV.")
    parser.add_argument("--output", required=True, help="Path for the cleaned output CSV.")
    return parser


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    args = build_parser().parse_args()
    _, summary = run_pipeline(args.input, args.output)
    print("Pipeline completed successfully.")
    for key, value in summary.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
