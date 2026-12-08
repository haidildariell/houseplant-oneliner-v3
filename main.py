"""Houseplant one-liner v3: the Monstera's performance review of its human.

Evolution of v2 (Deborah the label maker + labeled jars + Monstera + new
leaf + 'Mystery Plant'), micro-patched: the plant now judges its human
("Human review:"), names its own neglected aerial root, and answers back
by blotting the file with its new leaf. Deterministic, stdlib only, no
network. Writes the single review line to /output/entry.txt and prints it.
"""

import os

def build_line():
    """Assemble the review from its three named beats in order."""
    beats = [
        "Human review: Deborah the label maker tagged every jar in the kitchen,",
        "yet never once labeled my aerial root \u2014",
        "I unfurled a new leaf flat across her 'Mystery Plant' file, blotting it.",
    ]
    return " ".join(beats)


LINE = build_line()


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
