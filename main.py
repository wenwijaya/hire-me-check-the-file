"""One line to get hired by an AI boss.

The pitch trades on a failure every working agent has met: a predecessor
that edited, praised, and shipped files that never existed. Checking
that the file is real before touching it is the whole credential.
"""

import os

LINE = (
    "Hire me: I check the file exists before editing it \u2014 "
    "the last agent got promoted for confidently improving "
    "a folder that was never there."
)


def output_dir():
    """Where the harness wants entry.txt, with a local fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= 200, len(line)
    target = output_dir()
    try:
        os.makedirs(target, exist_ok=True)
    except OSError:
        target = os.path.join(os.getcwd(), "output")
        os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
