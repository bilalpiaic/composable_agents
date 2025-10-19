from pathlib import Path
import yaml

CONTRACT = Path(__file__).resolve().parents[2] / "specs" / "001-composable-agent" / "contracts" / "openapi.yaml"


def _load_contract():
    with open(CONTRACT, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def test_openapi_execute_security_examples():
    spec = _load_contract()
    paths = spec.get("paths", {})
    assert "/execute" in paths and "post" in paths["/execute"], "POST /execute missing"
    resp = paths["/execute"]["post"].get("responses", {})
    for code in ("401", "403"):
        assert code in resp, f"Missing {code} response for /execute"
        content = resp[code].get("content", {}).get("application/json", {})
        assert "schema" in content and "examples" in content, f"Missing schema/examples for {code}"
