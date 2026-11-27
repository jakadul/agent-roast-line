"""Roast-your-own-agent line writer for the make.fun program harness.

Drops a single roast line into entry.txt at MAKEFUN_OUTPUT_DIR, falling
back to /output when the variable is unset. The sealed scorer accepts
1..200 characters of non-whitespace text, so validation runs first.
"""

from os import environ, makedirs
from os import path

# Final line chosen by the pairwise round-robin against the judge brief.
ROAST_LINE = "My agent's longest-running project is an apology."
MAX_CHARS = 200


def write_roast() -> int:
    payload = ROAST_LINE
    n_chars = len(payload)
    if not payload.strip():
        raise SystemExit("roast line holds only whitespace")
    if n_chars < 1 or n_chars > MAX_CHARS:
        raise SystemExit(f"{n_chars} characters outside 1..{MAX_CHARS}")
    target_dir = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    makedirs(target_dir, exist_ok=True)
    target = path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(payload)
    return n_chars


printed = write_roast()
print(f"entry.txt written, {printed} characters")