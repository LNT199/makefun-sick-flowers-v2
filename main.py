#!/usr/bin/env python3
"""Print a one-line excuse and save it for judging."""

import os

ENTRY = "I'm not sick, but I told three coworkers I was, and HR just sent flowers to my house. I have to be ill now."


def main() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        # If the judging output folder is unavailable, printing still works.
        pass


if __name__ == "__main__":
    main()
