from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List

import yaml
from pydantic import ValidationError

from src.models.manifests import AgentManifest


def load_doc(path: Path) -> Dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() in {".yaml", ".yml"}:
        return yaml.safe_load(text)
    return json.loads(text)


def iter_manifest_files(root: Path) -> List[Path]:
    exts = {".json", ".yaml", ".yml"}
    return [p for p in root.rglob("*") if p.is_file() and p.suffix.lower() in exts]


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate manifests under a directory")
    parser.add_argument("--input", required=True, help="Path to directory of manifests")
    args = parser.parse_args()

    root = Path(args.input).resolve()
    if not root.exists() or not root.is_dir():
        print(f"Input path does not exist or is not a directory: {root}")
        return 2

    files = iter_manifest_files(root)
    if not files:
        print("No manifest files found (json/yaml)")
        return 1

    errors = 0
    for f in files:
        try:
            data = load_doc(f)
            AgentManifest.model_validate(data)
            print(f"PASS: {f}")
        except ValidationError as ve:
            errors += 1
            print(f"FAIL: {f}")
            for err in ve.errors():
                loc = "/".join(str(x) for x in err.get("loc", []))
                print(f"  - path=/{loc} msg={err.get('msg')} type={err.get('type')}")
        except Exception as e:
            errors += 1
            print(f"ERROR: {f}: {e}")

    return 0 if errors == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
