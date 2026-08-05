from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml


def load_contract(contract_path: Path) -> dict[str, Any]:
    """Load and perform basic validation on a YAML data contract."""

    if not contract_path.exists():
        raise FileNotFoundError(
            f"Contract file does not exist: {contract_path}"
        )

    with contract_path.open("r", encoding="utf-8") as file:
        contract = yaml.safe_load(file)

    if not isinstance(contract, dict):
        raise ValueError("The contract must contain a YAML object.")

    required_sections = {
        "dataset_name",
        "contract_version",
        "columns",
        "dataset_rules",
    }

    missing_sections = required_sections - set(contract)

    if missing_sections:
        raise ValueError(
            f"Contract is missing required sections: "
            f"{sorted(missing_sections)}"
        )

    if not isinstance(contract["columns"], dict):
        raise ValueError("The contract columns section must be an object.")

    return contract