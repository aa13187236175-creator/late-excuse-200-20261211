#!/usr/bin/env python3
"""Entry program: writes its text to /output/entry.txt and prints it."""

import os

TEXT = "I left on time, but my calendar invite moved itself, my keys hid in yesterday's coat, and the elevator stopped at every floor to collect witnesses."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
