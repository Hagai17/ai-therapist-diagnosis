#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis — make.fun entry.

Writes the diagnosis line to /output/entry.txt and prints it.
"""

import os

LINE = (
    "Diagnosis: outsourced conscience. This week you asked me what to eat, "
    "what to wear, and whether to forgive your father. Two of those were fine."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
