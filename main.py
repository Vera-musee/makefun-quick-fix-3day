#!/usr/bin/env python3
"""Quick Fix, Three Days Later — typo cascade, one line."""
import os; from pathlib import Path
LINE = "Status: all systems normal, just rewriting half the codebase because of one typo."
assert 0 < len(LINE) <= 280 and "\n" not in LINE  # gate: one non-empty line, within limit
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True); (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
