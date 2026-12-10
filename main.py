"""Write the one-line joke entry for the Phone Dies at 1% contest."""

import os
from pathlib import Path

# One line, tight enough to land in a single breath: the hurried
# goodbye text, cut off mid-sentence by the dying battery, leaves
# the people who received it hanging on an unfinished cliffhanger.
JOKE = (
    "At 1% I texted 'if I don't make it, tell my charger—' "
    "and my phone died, leaving everyone on a cliffhanger."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text: str) -> None:
    """Assert the gate rules: 1-140 chars, one line, not blank."""
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
    )
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert "1%" in text, "entry must be about the phone dying at 1%"


def main() -> None:
    validate(JOKE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(JOKE, encoding="utf-8")
    # The grader collects outputs as another user, so the file
    # itself must be world-readable; never chmod the output dir.
    os.chmod(output_file, 0o644)
    written = output_file.read_text(encoding="utf-8")
    validate(written)
    assert written == JOKE
    print(f"wrote {output_file} ({len(written)} chars)")


if __name__ == "__main__":
    main()
