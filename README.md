# AI Data Contract Guardian

AI Data Contract Guardian is a data engineering project that monitors upstream datasets for schema changes and data-quality failures using versioned YAML data contracts.

## Overview

The project ingests earthquake data from the USGS API, preserves the original API response, converts nested GeoJSON records into a structured tabular format, and validates the resulting dataset against defined schema and quality expectations.

## Implemented Features

- USGS earthquake API ingestion
- Raw JSON response preservation
- Nested GeoJSON normalization using Python and pandas
- Parquet output generation
- Versioned YAML data contract
- Missing-column detection
- Unexpected-column detection
- Primary-key duplicate validation
- Required-field null validation
- Numeric range validation
- Allowed-value validation
- Minimum record-count validation
- Structured schema and data-quality validation results

## Data Flow

```text
USGS Earthquake API
        |
        v
Raw GeoJSON
        |
        v
Normalized pandas DataFrame
        |
        v
Parquet Dataset
        |
        v
YAML Data Contract
        |
        v
Schema and Data-Quality Validation
```

## Technology Stack

- Python
- pandas
- PyArrow
- PyYAML
- Requests
- Pytest

## Project Structure

```text
AI-Data-Contract-Guardian/
├── contracts/
│   └── usgs_earthquakes_v1.yaml
├── scripts/
│   ├── run_usgs_ingestion.py
│   ├── test_quality_validation.py
│   └── test_schema_validation.py
├── src/
│   ├── ingestion/
│   └── validation/
├── requirements.txt
└── README.md
```

## Run Locally

Create and activate a Python virtual environment, then install the dependencies:

```bash
pip install -r requirements.txt
```

Run the USGS ingestion:

```bash
python scripts/run_usgs_ingestion.py
```

Run schema validation:

```bash
python scripts/test_schema_validation.py
```

Run data-quality validation:

```bash
python scripts/test_quality_validation.py
```
