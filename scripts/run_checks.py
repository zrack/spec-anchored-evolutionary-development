#!/usr/bin/env python3
"""Run all dependency-free checks for the public SAED distribution."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]


def run(label: str, argv: list[str]) -> int:
    print(f"==> {label}", flush=True)
    result = subprocess.run(argv, cwd=ROOT, check=False)
    if result.returncode:
        print(f"{label}: FAIL ({result.returncode})", file=sys.stderr)
    else:
        print(f"{label}: PASS")
    return result.returncode


def main() -> int:
    checks = (
        (
            "distribution contract",
            [sys.executable, "scripts/validate_methodology.py"],
        ),
        (
            "unit tests",
            [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", "test_*.py", "-v"],
        ),
        (
            "Python syntax",
            [sys.executable, "-m", "compileall", "-q", "scripts", "tests"],
        ),
    )
    for label, argv in checks:
        code = run(label, argv)
        if code:
            return code
    print("All SAED public checks: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
