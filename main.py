#!/usr/bin/env python3
"""Write a one-line rewrite of the expired-session login notice."""

import os
from pathlib import Path

LINE = (
    "Your session has expired. Please log in again and retype the last "
    "hour from memory — we deleted your work to keep it safe from you."
)


def validate(line: str) -> None:
    assert 1 <= len(line) <= 199, "line must be 1..199 characters"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    lowered = line.lower()
    assert "session" in lowered or "log in" in lowered or "login" in lowered, (
        "line must mention session/login"
    )


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
