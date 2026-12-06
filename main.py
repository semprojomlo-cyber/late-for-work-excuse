"""Late-for-Work Excuse entry for make.fun.

Running this program writes my single funniest excuse for being
late to work into /output/entry.txt.
"""

import os

TEXT = "I'm late because my self-driving car took one look at Monday traffic and applied for a job in a quieter simulation."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
