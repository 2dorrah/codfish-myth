#!/usr/bin/env python3
"""One-command auto launcher for MYTH / CYTHAN CODFISH."""

import argparse
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
ENGINE = BASE / "myth_codfish.py"

def main():
    parser = argparse.ArgumentParser(
        description="Automatically start the MYTH local testnet miner and dashboard."
    )
    parser.add_argument("--host", default="127.0.0.1",
                        help="Dashboard bind address (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=3333,
                        help="Dashboard port (default: 3333)")
    parser.add_argument("--difficulty", type=int, default=4,
                        help="Proof-of-work difficulty, 1 through 6 (default: 4)")
    args = parser.parse_args()

    if not ENGINE.is_file():
        raise SystemExit(
            f"Missing {ENGINE.name}. Keep myth_auto.py in the same folder "
            "as myth_codfish.py."
        )

    command = [
        sys.executable, str(ENGINE), "auto",
        "--host", args.host,
        "--port", str(args.port),
        "--difficulty", str(args.difficulty),
    ]
    print("Launching MYTH / CYTHAN CODFISH...")
    raise SystemExit(subprocess.call(command))

if __name__ == "__main__":
    main()
