"""The Funniest Excuse for Missing a Meeting — one sentence, at most 20 words."""

import os

ENTRY = (
    "Sorry, the 9:55 reminder popped up, I snoozed it confidently, "
    "and my brain filed the meeting under 'handled'."
)


def main() -> None:
    # Gate: one English sentence, at most 20 words, nothing more.
    assert ENTRY.endswith(".")
    assert 1 <= len(ENTRY.split()) <= 20
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
