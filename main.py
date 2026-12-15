#!/usr/bin/env python3
import os
from pathlib import Path
LINE = "Status: all systems normal, just rewriting half the codebase because of one typo."
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")); out.mkdir(parents=True, exist_ok=True)
assert 0 < len(LINE) <= 140 and LINE.endswith(".")
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8"); print(LINE)
