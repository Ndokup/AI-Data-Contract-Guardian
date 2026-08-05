from __future__ import annotations

from typing import Any

import pandas as pd


def validate_quality(
    dataframe: pd.DataFrame,
    contract: dict[str, Any],
) -> dict[str, Any]:
    """Validate dataset-level and column-level data quality rules."""

    failures: list[dict[str, Any]] = []

    dataset_rules = contract.get("dataset_rules", {})
    column_rules = contract.get("columns", {})
    primary_keys = contract.get("primary_key", [])

    # 1. Minimum record count
    minimum_record_count = dataset_rules.get("minimum_record_count", 0)
    actual_record_count = len(dataframe)

    if actual_record_count < minimum_record_count:
        failures.append(
            {
                "rule": "minimum_record_count",
                "expected": minimum_record_count,
                "actual": actual_record_count,
            }
        )

    # 2. Duplicate primary keys
    duplicate_count = 0

    if primary_keys and all(
        column in dataframe.columns for column in primary_keys
    ):
        duplicate_count = int(
            dataframe.duplicated(subset=primary_keys, keep=False).sum()
        )

        maximum_duplicate_count = dataset_rules.get(
            "maximum_duplicate_count",
            0,
        )

        if duplicate_count > maximum_duplicate_count:
            failures.append(
                {
                    "rule": "maximum_duplicate_count",
                    "columns": primary_keys,
                    "expected_maximum": maximum_duplicate_count,
                    "actual": duplicate_count,
                }
            )

    # 3. Column validations
    column_results: dict[str, Any] = {}

    for column_name, rules in column_rules.items():
        if column_name not in dataframe.columns:
            continue

        series = dataframe[column_name]
        column_failures: list[dict[str, Any]] = []

        null_count = int(series.isna().sum())
        null_percentage = (
            round((null_count / len(dataframe)) * 100, 2)
            if len(dataframe) > 0
            else 0.0
        )

        # Nullable validation
        if rules.get("nullable") is False and null_count > 0:
            column_failures.append(
                {
                    "rule": "nullable",
                    "expected": False,
                    "null_count": null_count,
                }
            )

        non_null_series = series.dropna()

        # Minimum value validation
        if "minimum" in rules and not non_null_series.empty:
            invalid_count = int(
                (non_null_series < rules["minimum"]).sum()
            )

            if invalid_count > 0:
                column_failures.append(
                    {
                        "rule": "minimum",
                        "expected": rules["minimum"],
                        "invalid_count": invalid_count,
                    }
                )

        # Maximum value validation
        if "maximum" in rules and not non_null_series.empty:
            invalid_count = int(
                (non_null_series > rules["maximum"]).sum()
            )

            if invalid_count > 0:
                column_failures.append(
                    {
                        "rule": "maximum",
                        "expected": rules["maximum"],
                        "invalid_count": invalid_count,
                    }
                )

        # Allowed values validation
        allowed_values = rules.get("allowed_values")

        if allowed_values and not non_null_series.empty:
            invalid_values = sorted(
                set(non_null_series.astype(str)) - set(allowed_values)
            )

            if invalid_values:
                invalid_count = int(
                    (~non_null_series.astype(str).isin(allowed_values)).sum()
                )

                column_failures.append(
                    {
                        "rule": "allowed_values",
                        "allowed_values": allowed_values,
                        "invalid_values": invalid_values,
                        "invalid_count": invalid_count,
                    }
                )

        column_results[column_name] = {
            "null_count": null_count,
            "null_percentage": null_percentage,
            "failures": column_failures,
        }

        for failure in column_failures:
            failures.append(
                {
                    "column": column_name,
                    **failure,
                }
            )

    quality_passed = len(failures) == 0

    return {
        "dataset_name": contract["dataset_name"],
        "contract_version": contract["contract_version"],
        "quality_passed": quality_passed,
        "record_count": actual_record_count,
        "duplicate_count": duplicate_count,
        "failure_count": len(failures),
        "failures": failures,
        "column_results": column_results,
    }