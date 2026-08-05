from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Allows Python to import the src package when this script is executed directly.
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.ingestion.usgs import fetch_earthquakes, normalize_earthquakes


RAW_DIR = PROJECT_ROOT / "data" / "raw" / "usgs"
NORMALIZED_DIR = PROJECT_ROOT / "data" / "validated" / "usgs"


def main() -> None:
    run_timestamp = datetime.now(timezone.utc)
    run_id = run_timestamp.strftime("%Y%m%dT%H%M%SZ")
    ingestion_date = run_timestamp.strftime("%Y-%m-%d")

    raw_output_dir = RAW_DIR / f"ingestion_date={ingestion_date}"
    normalized_output_dir = (
        NORMALIZED_DIR / f"ingestion_date={ingestion_date}"
    )

    raw_output_dir.mkdir(parents=True, exist_ok=True)
    normalized_output_dir.mkdir(parents=True, exist_ok=True)

    print("Starting USGS earthquake ingestion...")

    payload = fetch_earthquakes()

    raw_file = raw_output_dir / f"earthquakes_{run_id}.json"

    with raw_file.open("w", encoding="utf-8") as file:
        json.dump(payload, file, indent=2)

    dataframe = normalize_earthquakes(payload)

    if dataframe.empty:
        raise ValueError("USGS API returned no earthquake records.")

    parquet_file = (
        normalized_output_dir / f"earthquakes_{run_id}.parquet"
    )

    dataframe.to_parquet(parquet_file, index=False)

    print("\nIngestion completed successfully.")
    print(f"Run ID: {run_id}")
    print(f"Records extracted: {len(dataframe)}")
    print(f"Raw JSON file: {raw_file}")
    print(f"Parquet file: {parquet_file}")

    print("\nData types:")
    print(dataframe.dtypes)

    print("\nSample records:")
    print(
        dataframe[
            [
                "earthquake_id",
                "event_time",
                "magnitude",
                "place",
                "latitude",
                "longitude",
            ]
        ].head()
    )


if __name__ == "__main__":
    main()