#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Running this program writes one line, at most 200 characters,
into entry.txt in the output folder the grader hands us: the
funniest excuse for being late, in a single line.

Choosing the line
-----------------
Five drafts were written, each from a different exact late
moment, then scored against the judge's published order: a
funny excuse for being late first, a punchline you get in two
seconds second, specific and absurd third, surprising and
deadpan fourth, and shorter and cleaner fifth.

The drafts:
1. The GPS: at 8:17 the GPS reroutes through the cemetery,
   announces "you have arrived", and arguing with that kind
   of confidence feels wrong.
2. The toddler: a neighbour's 4-year-old says "watch this"
   at 8:03 and climbs onto the mailbox, so leaving would
   make the speaker an accomplice.
3. The punctual bus: the 8:04 bus arrives at 8:04 for the
   first time in six years, and the speaker is not
   emotionally prepared to board it.
4. The alarm negotiation: the 7:00 alarm is negotiated with
   until 7:40, ending in a settlement neither side likes.
5. The full train: three minutes away for forty minutes,
   because every 8:12 train arrives full of people who have
   also been three minutes away since 7:30.

Scoring, out of 5 per criterion in the judge's order:
1. GPS cemetery      5 / 5 / 5 / 5 / 4  -- wins
2. Toddler mailbox   5 / 4 / 5 / 4 / 3
3. Punctual bus      5 / 4 / 4 / 4 / 4
4. Alarm settlement  5 / 4 / 3 / 3 / 4
5. Full train        5 / 3 / 4 / 3 / 3

Draft 1 wins: the 8:17 timestamp and the cemetery are exact
details a reader can see, the absurdity is delivered deadpan
as if the GPS had the final word, and the twist -- not
arguing with that confidence -- lands last, in one read,
with no explanation after it.
The toddler draft is vivid but needs a longer setup; the
bus and alarm drafts are known shapes; the train draft
explains itself before it lands.
"""

import os
import sys

# First person, one exact moment, deadpan. The 8:17 timestamp
# and the cemetery do the specificity work; "you have arrived"
# is the absurd claim, and refusing to argue with it is the
# punchline nobody would dare say out loud.
LINE = (
    "Sorry — at 8:17 my GPS rerouted me through the cemetery, "
    "announced 'you have arrived,' and I wasn't going to argue "
    "with that kind of confidence."
)

# The gate takes 1 to 200 characters of UTF-8, not blank.
LIMIT = 200


def check(text):
    """Refuse anything the gate would refuse, before writing."""
    if not text.strip():
        raise ValueError("the line is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("the line must be one line")
    if len(text) > LIMIT:
        raise ValueError(
            "the line is %d characters; the limit is %d"
            % (len(text), LIMIT)
        )
    return text


def destination():
    """Where entry.txt goes: the grader's /output when present."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    # Local run: keep the artifact beside this file.
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def emit(folder, text):
    """Write the line with a trailing newline; return the path."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    # The grader may read as a different user than the one running us.
    os.chmod(path, 0o644)
    return path


def main():
    line = check(LINE)
    path = emit(destination(), line)
    print("entry.txt written: %d/%d characters -> %s"
          % (len(line), LIMIT, path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
