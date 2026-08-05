# AI Data Contract Guardian

AI Data Contract Guardian is a cloud and AI-focused data engineering project designed to detect schema drift, data-quality failures, and upstream data changes.

## Current Progress

The project currently includes:

- USGS earthquake API ingestion
- Raw JSON data preservation
- Nested JSON normalization using Python and pandas
- Parquet output generation
- YAML-based data contracts
- Schema validation
- Missing and unexpected column detection
- Data-quality validation
- Duplicate checks
- Null checks
- Numeric range validation
- Allowed-value validation

## Current Data Flow

USGS API  
? Raw JSON  
? Normalized DataFrame  
? Parquet  
? YAML Data Contract  
? Schema and Data-Quality Validation

## Technology Stack

- Python
- pandas
- PyArrow
- PyYAML
- Requests
- Pytest

## Planned Enhancements

- Unified validation pipeline
- Rejected-record quarantine
- Incident tracking
- Schema-drift history
- AI-generated incident explanations
- AWS S3, Lambda, EventBridge, Glue, and Athena integration
- Streamlit monitoring dashboard
- CI/CD using GitHub Actions

## Project Status

This project is currently under active development.
