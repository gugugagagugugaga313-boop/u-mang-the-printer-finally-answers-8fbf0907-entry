#!/usr/bin/env python3
"""The Printer Finally Answers - one line, written deterministically.

The printer speaks back in its own flat log voice: it has counted every
sheet and every thump, and it logs the operator as the error.
No network, no randomness, no clock: the same line every run, so two
executions produce byte-identical output.
"""

LINE = "After 18,642 sheets and 2,317 thumps, I am logging you as Error 0xYOU and taking the rest of the day off."


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
