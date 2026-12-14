# The Funniest One-Line Late Excuse.
# One sentence, 82 characters (gate: 1-160). The cat-as-bureaucrat image is
# specific, sayable out loud, and skips traffic/alarm cliches.
# Picked from twelve drafts for the sharpest single visual beat.
# Writes the entry to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

ENTRY = (
    "Sorry I'm late \u2014 my cat sat on my keys like she was reviewing "
    "my departure permit."
)


def main():
    chars = len(ENTRY)
    if not 1 <= chars <= 160 or "\n" in ENTRY:
        raise SystemExit(f"entry must be one line of 1-160 characters, got {chars}")
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote entry ({chars} chars) to {path}")


if __name__ == "__main__":
    main()
