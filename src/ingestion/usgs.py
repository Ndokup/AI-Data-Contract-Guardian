from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

import pandas as pd
import requests


USGS_API_URL = (
    "https://earthquake.usgs.gov/earthquakes/feed/v1.0/"
    "summary/all_day.geojson"
)


def fetch_earthquakes(timeout: int = 30) -> dict[str, Any]:
    """Fetch earthquake data from the USGS GeoJSON feed."""

    response = requests.get(USGS_API_URL, timeout=timeout)
    response.raise_for_status()

    payload: dict[str, Any] = response.json()
    return payload


def normalize_earthquakes(payload: dict[str, Any]) -> pd.DataFrame:
    """Flatten the USGS GeoJSON response into a DataFrame."""

    records: list[dict[str, Any]] = []

    for feature in payload.get("features", []):
        properties = feature.get("properties") or {}
        geometry = feature.get("geometry") or {}
        coordinates = geometry.get("coordinates") or []

        longitude = coordinates[0] if len(coordinates) > 0 else None
        latitude = coordinates[1] if len(coordinates) > 1 else None
        depth_km = coordinates[2] if len(coordinates) > 2 else None

        event_timestamp = properties.get("time")
        updated_timestamp = properties.get("updated")

        records.append(
            {
                "earthquake_id": feature.get("id"),
                "event_time": (
                    pd.to_datetime(event_timestamp, unit="ms", utc=True)
                    if event_timestamp is not None
                    else None
                ),
                "magnitude": properties.get("mag"),
                "place": properties.get("place"),
                "event_type": properties.get("type"),
                "status": properties.get("status"),
                "longitude": longitude,
                "latitude": latitude,
                "depth_km": depth_km,
                "source_updated_at": (
                    pd.to_datetime(updated_timestamp, unit="ms", utc=True)
                    if updated_timestamp is not None
                    else None
                ),
                "ingested_at": datetime.now(timezone.utc),
            }
        )

    return pd.DataFrame(records)