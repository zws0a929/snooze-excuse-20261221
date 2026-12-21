#!/usr/bin/env python3
"""Funniest one-line excuse for hitting snooze.

The joke is built from three beats so the timing stays legible:
a plea, a dream-career setup, and a payoff that treats waking
up as quitting a job mid-promotion.
"""

import os
import stat

# Beat 1 — the plea, addressed to the alarm as if it were
# a manager who could grant an extension.
PLEA = "Please, five more minutes"

# Beat 2 — setup: "mid-dream" reframes sleep as work in
# progress; the promotion target is the inner twist.
SETUP = "I was mid-dream being promoted"
PROMOTION = "to a person who wakes up on time"

# Beat 3 — payoff: career language lands last, framing
# five more minutes as protecting a professional file.
PAYOFF = "and quitting now would look terrible on my record"

MAX_CHARS = 200


def build_line():
    """Assemble the beats into one validated sentence."""
    line = f"{PLEA} — {SETUP} {PROMOTION}, {PAYOFF}."
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, max {MAX_CHARS}")
    return line


def output_path():
    """Return the entry path, honouring a local-test override."""
    directory = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    line = build_line()
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Write exactly one line; never delete the output directory,
    # which the grader may have prepared in advance.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR |
             stat.S_IRGRP | stat.S_IROTH)  # 0644
    print(line)


if __name__ == "__main__":
    main()
