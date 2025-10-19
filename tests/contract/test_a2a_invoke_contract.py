from pathlib import Path
import yaml

CONTRACT = Path(__file__).resolve().parents[2] / "specs" / "001-composable-agent" / "contracts" / "openapi.yaml"


def _load_contract():
    with open(CONTRACT, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def test_openapi_invoke_security_and_timeout_examples():
    spec = _load_contract()
    paths = spec.get("paths", {})
    assert "/a2a/invoke" in paths and "post" in paths["/a2a/invoke"], "POST /a2a/invoke missing"
    resp = paths["/a2a/invoke"]["post"].get("responses", {})
    for code in ("401", "403", "408"):
        assert code in resp, f"Missing {code} response for /a2a/invoke"
    # check examples presence
    for code in ("401", "403", "408"):
        content = resp[code].get("content", {}).get("application/json", {})
        assert "schema" in content and "examples" in content, f"Missing schema/examples for {code}"
