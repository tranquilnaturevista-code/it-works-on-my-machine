"""It Works on My Machine: One Line Excuse entry.

Writes one single-line excuse to /output/entry.txt, as required by
the make.fun bounty. The output is fixed and deterministic, and its
specificity is the joke's mechanism: the /etc/hosts entry silently
rerouted api.prod to 127.0.0.1, so every "production" check really
hit the developer's laptop — hence the demo that passed locally at
09:41 while the CEO watched the real server, which no local test
had ever touched, burn. The precise timestamp and witness turn a
generic excuse into a confession with a paper trail.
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
