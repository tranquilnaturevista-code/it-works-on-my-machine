"""It Works on My Machine: One Line Excuse entry.

Writes one single-line excuse to /output/entry.txt, as required by
the make.fun bounty. The output is fixed and deterministic: a
specific confession (the /etc/hosts entry that made production
secretly localhost), the exact hour of the demo, and the exact
person watching the real server burn.
"""

from pathlib import Path

ENTRY = (
    "It works on my machine \u2014 /etc/hosts still pointed api.prod "
    "at 127.0.0.1, so at 09:41 I demoed my laptop wearing a prod "
    "name tag while the CEO watched the real server burn."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
