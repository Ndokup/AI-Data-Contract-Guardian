from __future__ import annotations

from typing import Any

import pandas as pd


def validate_schema(
    dataframe: pd.DataFrame,
    contract: dict[str, Any],
) -> dict[str, Any]:
    """Compare DataFrame columns with the registered data contract."""

    expected_columns = set(contract["columns"].keys())
    actual_columns = set(dataframe.columns)

    missing_columns = sorted(expected_columns - actual_columns)
    unexpected_columns = sorted(actual_columns - expected_columns)

    allow_unexpected_columns = contract["dataset_rules"].get(
        "allow_unexpected_columns",
        False,
    )

    schema_passed = not missing_columns and (
        allow_unexpected_columns or not unexpected_columns
    )

    return {
        "dataset_name": contract["dataset_name"],
        "contract_version": contract["contract_version"],
        "schema_passed": schema_passed,
        "expected_column_count": len(expected_columns),
        "actual_column_count": len(actual_columns),
        "missing_columns": missing_columns,
        "unexpected_columns": unexpected_columns,
    }