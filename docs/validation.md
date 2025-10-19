# Manifest Validation Instructions

This document explains how to validate Skill/Subagent/MCP manifests against the provided schemas or Pydantic models.

## Prerequisites
- Python 3.11+
- Project dependencies installed

## Run the validator

Use the validation CLI:

- python -m src.cli.validate_manifests --input specs/001-composable-agent/examples/valid/
- python -m src.cli.validate_manifests --input specs/001-composable-agent/examples/invalid/

## Expected results
- Valid manifests: pass with no errors
- Invalid manifests: produce errors including exact JSON pointer/path to the offending field

## Notes
- Example manifests reside under `specs/001-composable-agent/examples/`
- The validator uses the same models/schemas referenced in the data model
