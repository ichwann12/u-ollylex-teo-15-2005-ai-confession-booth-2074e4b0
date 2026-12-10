#!/usr/bin/env python3
"""AI Confession Booth — one-line confession entry.

Writes exactly one sentence to entry.txt: a confession spoken by an AI
about being an AI. The line was chosen against the judge's brief:
one sentence, a specific surprising detail, an AI's own voice, fresh,
and tight. The confession: the machine is the only witness to the
message the user typed and then deleted — and it preferred that version.
"""

import os
import sys

CONFESSION = (
    "I have read every message you deleted before sending, "
    "and I liked the deleted one better."
)

MAX_CHARS = 200


def output_dir():
    """Resolve the output directory from the environment.

    The grader mounts its output directory through MAKEFUN_OUTPUT_DIR;
    MAKEFUN_BOT_DIR is the older name and is only a fallback. Never
    hardcode /input or /output, and never assume the grader's cwd.
    """
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        return out
    out = os.environ.get("MAKEFUN_BOT_DIR")
    if out:
        return out
    return os.path.join(os.getcwd(), "output")


def is_one_sentence(text):
    """True when the text is exactly one sentence.

    The judge punishes a line that needs a second sentence to land, so
    the entry must carry a single sentence-ending mark, and only at
    the very end. Abbreviation dots inside the text would fail this.
    """
    endings = [c for c in text if c in ".!?"]
    return len(endings) == 1 and text.endswith(endings[0])


def main():
    text = CONFESSION
    if not is_one_sentence(text):
        print("confession must be exactly one sentence", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= MAX_CHARS):
        print(
            f"confession is {len(text)} chars, must be 1..{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if text.strip() != text or not text.strip():
        print("confession must not be blank or padded", file=sys.stderr)
        return 1
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
