from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path
import uvicorn


def main() -> int:
    parser = argparse.ArgumentParser(description="Start composable agent service")
    parser.add_argument("--host", default=os.getenv("HOST", "0.0.0.0"))
    parser.add_argument("--port", type=int, default=int(os.getenv("PORT", "8000")))
    parser.add_argument("--reload", action="store_true", help="Enable reload (dev)")
    args = parser.parse_args()
    # Ensure 'src' is on sys.path so module 'app' resolves
    src_dir = Path(__file__).resolve().parents[1]
    if str(src_dir) not in sys.path:
        sys.path.insert(0, str(src_dir))

    uvicorn.run("app.main:app", host=args.host, port=args.port, reload=args.reload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
