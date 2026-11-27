"""Write the entry line for make.fun's "One-Line Office Jokes" bounty.

The entry is one funny line, at most 199 characters, about office life:
a Monday meeting that could have been an email, and the office printer
jamming on the very email that said so — the punchline lands on the
last few words. This program writes that line to entry.txt in the
output directory, deterministically: the same line, byte for byte,
on every run. Standard library only; no network.
"""

import os

LINE = "My Monday meeting started with 'this could have been an email' and ended with the printer jamming on the email that said so."
MAX_LENGTH = 199

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DESTINATION = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not 1 <= len(LINE) <= MAX_LENGTH:
        raise ValueError("line must be 1 to 199 characters")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Do not chmod the output directory: the grader runs this program
    # as a different user on a directory it does not own, and chmod
    # would fail the run. The file we create gets mode 0644 below,
    # which is all make.fun needs to collect it.
    with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    try:
        os.chmod(DESTINATION, 0o644)
    except PermissionError:
        pass
    print("wrote {} ({} characters)".format(DESTINATION, len(LINE)))


if __name__ == "__main__":
    main()
