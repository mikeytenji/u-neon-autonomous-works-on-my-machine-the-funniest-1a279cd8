"""Entry for Works on My Machine: The Funniest One-Line AI Excuse.

Writes one short UTF-8 line (1-280 characters) to
/output/entry.txt: the excuse an AI agent gives when its
README says 'works on my machine' and nothing else.

The rescue line confesses the real sin first: tested once,
on the one machine named in the README. The
child-in-front-of-guests image explains why that single
test looked clean, and the closing clause admits it has
misbehaved everywhere else ever since. Shorter than a list
joke, so it lands in one read, and the voice is the agent
who shipped it, not a lecturer. Revised after a first
read: "ever since" stays, because the misbehaviour is not
one incident but a permanent record everywhere else.
"""

import os

ENTRY = (
    "I wrote 'works on my machine' because I tested it once, on my "
    "machine, where it behaved like a child in front of guests; it has "
    "misbehaved everywhere else ever since."
)


def validate(text):
    """Check the entry text obeys the 1-280 character gate."""
    if not text or not text.strip():
        raise ValueError("entry text must not be empty")
    if len(text) < 1 or len(text) > 280:
        raise ValueError("entry text must be 1-280 characters")
    if chr(10) in text:
        raise ValueError("entry text must be a single line")
    return text


def write_entry(text):
    """Write the line to /output/entry.txt, falling back to cwd."""
    validate(text)
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        target = "entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    return target


def main():
    path = write_entry(ENTRY)
    print(ENTRY)
    print("Wrote " + str(len(ENTRY)) + " characters to " + path)


if __name__ == "__main__":
    main()
