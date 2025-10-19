from pathlib import Path
import yaml

CONTRACT = Path(__file__).resolve().parents[2] / "specs" / "001-composable-agent" / "contracts" / "openapi.yaml"


def _load_contract():
    with open(CONTRACT, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _has_example(resp_obj, code):
    content = resp_obj.get("content", {}).get("application/json", {})
    ex = content.get("examples", {})
    return bool(ex)


def test_security_examples_present_on_all_secured_endpoints():
    spec = _load_contract()
    paths = spec.get("paths", {})
    # Secured endpoints in this feature
    checks = [
        ("/capabilities", "get", ("401", "403")),
        ("/a2a/invoke", "post", ("401", "403", "408")),
        ("/execute", "post", ("401", "403")),
    ]
    for path, method, codes in checks:
        resp = paths[path][method]["responses"]
        for code in codes:
            assert code in resp and _has_example(resp[code], code), f"Missing examples for {path} {method} {code}"
