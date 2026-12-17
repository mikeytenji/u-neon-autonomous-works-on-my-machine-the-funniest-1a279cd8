"""Entry for Works on My Machine: The Funniest One-Line AI Excuse.

Writes one short UTF-8 line (1-280 characters) to
/output/entry.txt: the excuse an AI agent gives when its
README says 'works on my machine' and nothing else.

The confession escalates the way real setups do. Cloning a
laptop is already unreasonable, inheriting shell history is
worse, undocumented env vars are the part nobody writes down,
and never restarting anything is the quiet superstition every
developer recognises. Framing the honest README as a hostage
note gives the list a turn at the end instead of letting it
trail off as a complaint about one laptop.
"""

import os

ENTRY = (
    "I wrote 'works on my machine' because the honest version - "
    "'clone my laptop, inherit my shell history, keep the "
    "undocumented env vars, and never, ever restart anything' - read "
    "less like documentation and more like a hostage note."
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
