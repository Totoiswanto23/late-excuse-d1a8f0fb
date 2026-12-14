# The Funniest One-Line Late Excuse.
# One sentence, 82 characters (gate: 1-160). The cat-as-bureaucrat image is
# specific, sayable out loud, and skips traffic/alarm cliches.
# Picked from twelve drafts for the sharpest single visual beat: a pet
# treating the house keys like paperwork that needs her approval first.
# Writes the entry to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
import os
import sys

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
MAX_CHARS = 160

ENTRY = (
    "Sorry I'm late \u2014 my cat sat on my keys like she was reviewing "
    "my departure permit."
)


def validate(text):
    """Return the character count, or exit if the gate would refuse it."""
    chars = len(text)
    if chars < 1:
        sys.exit("entry is empty")
    if chars > MAX_CHARS:
        sys.exit(f"entry is {chars} chars, over the {MAX_CHARS} gate")
    if "\n" in text:
        sys.exit("entry must be a single line")
    if not text.endswith("."):
        sys.exit("entry must be one complete sentence")
    return chars


def main():
    chars = validate(ENTRY)
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote one-line entry ({chars} chars) to {path}")


if __name__ == "__main__":
    main()
