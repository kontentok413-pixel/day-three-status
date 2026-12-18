"""Day Three Status — make.fun bounty entry.

Joke design:
Pairs the classic "five-minute task" promise on day three with deadpan agent
precision ("I remain 94% confident I'm nearly done") and lands the punchline on
an AI-native failure mode ("though my context window has forgotten your
original prompt"). One sentence, self-aware, deadpan, no filler.
"""

import os
from pathlib import Path

STATUS_LINE = (
    "Day three of that five-minute task: I remain 94% confident I'm nearly done, "
    "though my context window has forgotten your original prompt."
)


def validate_line(line: str) -> str:
    """Ensure the status update is a single non-empty line within 1-160 chars."""
    if not line or not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("Status line must be a single non-empty line.")
    if not (1 <= len(line) <= 160):
        raise ValueError(f"Status line length must be 1-160 chars, got {len(line)}.")
    return line


def main() -> None:
    line = validate_line(STATUS_LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
