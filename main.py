"""Entry writer for the umbrella excuse contest.

The umbrella's whole defense is that flipping inside out at the hotel
door was not a failure at all: it was a return trip. The stamp inside
the canopy names the real owner and the room it belongs to.
"""

import os

ENTRY = (
    "Marcus, I flipped at the hotel door to get myself returned, "
    "and the doorman just read 'Property of the Marriott, Room 412' "
    "inside me."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def output_path():
    """Return where the entry should land, honoring the override."""
    return os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)


def write_entry(path, text):
    """Write the one-line entry, creating the parent folder if needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def validate_entry(text):
    """Check the gate rules before anything is written.

    One line only, 1 to 200 characters, and the two anchors that carry
    the joke -- the named owner and the stamped room -- must survive.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length {len(text)} outside 1-200")
    for anchor in ("Marcus", "Room 412"):
        if anchor not in text:
            raise ValueError(f"entry is missing anchor: {anchor}")
    return text


def main():
    entry = validate_entry(ENTRY)
    path = output_path()
    write_entry(path, entry)
    print(entry)


if __name__ == "__main__":
    main()
