#!/usr/bin/env python3
"""Write the expired-session notice to the grader's output file."""

import os
from pathlib import Path


NOTICE = (
    "For your security, your session expired mid-sentence. "
    "Please log in again; we kept your password attempt, "
    "the CAPTCHA you passed, and the timestamp — everything "
    "except the sentence."
)

# The gate accepts exactly one non-empty line of at most 199 characters.
assert "\n" not in NOTICE
assert 1 <= len(NOTICE) <= 199
assert NOTICE.strip()


def clear_children(directory: Path) -> None:
    """Remove stale outputs without removing the (possibly mounted) directory."""
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            for nested in sorted(child.rglob("*"), reverse=True):
                if nested.is_dir() and not nested.is_symlink():
                    nested.rmdir()
                else:
                    nested.unlink()
            child.rmdir()
        else:
            child.unlink()


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    clear_children(output_dir)
    (output_dir / "entry.txt").write_text(NOTICE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
