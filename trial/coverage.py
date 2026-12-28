#!/usr/bin/env python3
"""Writes a coverage report in which each line of code is covered, except those with the comment "uncovered"."""
from pathlib import Path

lines = Path("src/main.rs").read_text(encoding="utf-8").splitlines()
code = [(i, "uncovered" not in line) for i, line in enumerate(lines, 1) if line.strip() and not line.strip().startswith("//")]
out = ["TN:", "SF:src/main.rs", *(f"DA:{i},{int(hit)}" for i, hit in code), "end_of_record"]
Path("target").mkdir(exist_ok=True)
Path("target/lcov.info").write_text("\n".join(out) + "\n", encoding="utf-8")
