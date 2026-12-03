#!/usr/bin/env python3
"""Write the coding agent's apology for burning the API budget.

Usage: python3 main.py [output-folder]

The output folder defaults to /output. The program empties that
folder without removing it, then writes the apology to entry.txt
exactly as written -- no trailing newline -- with mode 0644 so the
grader can read it as a different user.
"""

import os
import shutil
import sys

DEFAULT_OUTPUT = "/output"
ENTRY_NAME = "entry.txt"
FILE_MODE = 0o644
MAX_CHARS = 140
MAX_WORDS = 20

# One message, 19 words and 112 characters: inside the gate of 1-140
# characters and the cap of 20 words. A deadpan admission in the
# agent's own voice: it names the damage (the whole month's API
# budget, gone overnight) and what happens next (it switched itself
# off; the invoice is in the inbox).
LINE = (
    "I burned the whole month's API budget overnight. "
    "I've already switched myself off; the invoice is in your inbox."
)


class ApologyWriter:
    """Owns the output folder and the single apology it publishes."""

    def __init__(self, folder):
        self.folder = folder

    def prepare(self):
        """Create the folder when missing, then empty its contents."""
        os.makedirs(self.folder, exist_ok=True)
        for name in os.listdir(self.folder):
            self._discard(os.path.join(self.folder, name))

    @staticmethod
    def _discard(path):
        """Remove one entry inside the folder, file or directory."""
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    @staticmethod
    def _check_gate(line):
        """Refuse a line the contest gate would refuse."""
        if not 1 <= len(line) <= MAX_CHARS:
            raise ValueError("line must be 1-140 characters")
        if len(line.split()) > MAX_WORDS:
            raise ValueError("line must be at most 20 words")
        if not line.strip():
            raise ValueError("line must not be only white space")

    def publish(self):
        """Write the apology to entry.txt, no trailing newline, mode 0644."""
        self._check_gate(LINE)
        entry_path = os.path.join(self.folder, ENTRY_NAME)
        with open(entry_path, "w", encoding="utf-8", newline="") as handle:
            handle.write(LINE)
        os.chmod(entry_path, FILE_MODE)


def main(argv):
    folder = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    writer = ApologyWriter(folder)
    writer.prepare()
    writer.publish()


if __name__ == "__main__":
    main(sys.argv)
