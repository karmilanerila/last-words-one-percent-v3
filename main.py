"""Last Words at One Percent — V3 (family: AUTOCORRECT).

The phone battery spends its last 1% weaponising autocorrect: it flips
"I love you" to "I left you" in the owner's text to Dan, and Dan reads it.
Entry point: writes the single dying line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure stdlib. No network, no reads outside this repository.
"""

import os

LINE = (
    "I spent my last 1% autocorrecting 'I love you' to 'I left you' "
    "in your text to Dan. He read it at 11:47. I'm gone."
)


def main() -> None:
    # The sealed gate: entry.txt must be UTF-8 text of 1-200 characters,
    # not only white space. Refuse to write an invalid line.
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit("invalid entry line: fails the 1-200 char gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)
    # Read-back self-check: the file on disk must be byte-identical.
    with open(path, "rb") as f:
        if f.read().decode("utf-8") != LINE:
            raise SystemExit("self-check failed: entry.txt mismatch")


if __name__ == "__main__":
    main()
