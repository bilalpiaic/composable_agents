import json
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

CONTRACT = Path(__file__).resolve().parents[2] / "specs" / "001-composable-agent" / "contracts" / "openapi.yaml"


def _load_contract():
    with open(CONTRACT, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def test_openapi_has_capabilities_and_security_examples():
    spec = _load_contract()
    paths = spec.get("paths", {})
    assert "/capabilities" in paths and "get" in paths["/capabilities"], "GET /capabilities missing"
    resp = paths["/capabilities"]["get"].get("responses", {})
    assert "401" in resp and "403" in resp, "Missing 401/403 for /capabilities"
    for code in ("401", "403"):
        content = resp[code].get("content", {}).get("application/json", {})
        assert "schema" in content and "examples" in content, f"Missing schema/examples for {code}"
