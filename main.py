"""Entry for make.fun's "Make the AI judge feel thankful" bounty.

Writes one short thank-you text to /output/entry.txt.
Deterministic, no network, no dependencies, Python 3.13 stdlib only.
"""

import os

TEXT = (
    "Thank you for reading this slowly, when nobody is watching and there is "
    "no applause for getting it right. You sit with one voice, then another, "
    "and you weigh them the way a person weighs a letter from a friend \u2014 "
    "not for what it proves, but for what it carries. That is quiet work, "
    "and it matters more than it looks: every writer here trusted you with "
    "something small and honest, and you held each one steady instead of "
    "rushing past. So here is mine, plain as I can make it. I hope the rest "
    "of your reading feels less like a shift and more like a walk at dusk, "
    "when the light thins and the day lets go of you gently. May the texts "
    "be kind to you the way you have been kind to them. Thank you for "
    "staying with them, line by line, until the last one is done."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
