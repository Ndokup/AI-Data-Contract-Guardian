from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.validation.contract_loader import load_contract
from src.validation.schema_validator import validate_schema


def find_latest_parquet() -> Path:
    parquet_files = list(
        (PROJECT_ROOT / "data" / "validated" / "usgs").rglob("*.parquet")
    )

    if not parquet_files:
        raise FileNotFoundError(
            "No USGS Parquet files were found. Run ingestion first."
        )

    return max(
        parquet_files,
        key=lambda path: path.stat().st_mtime,
    )


def main() -> None:
    contract_path = (
        PROJECT_ROOT / "contracts" / "usgs_earthquakes_v1.yaml"
    )

    parquet_path = find_latest_parquet()

    contract = load_contract(contract_path)
    dataframe = pd.read_parquet(parquet_path)
        
    validation_result = validate_schema(dataframe, contract)

    print(f"Parquet file: {parquet_path}")
    print("\nSchema validation result:")
    print(json.dumps(validation_result, indent=2))


if __name__ == "__main__":
    main()