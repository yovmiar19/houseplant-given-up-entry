"""Entry for make.fun: One Line From a Houseplant That Has Given Up.

Writes a single line (at most 160 characters) to /output/entry.txt, in
the voice of the plant itself. The owner has finally noticed the plant
is dying and is about to drag it into the sun as a rescue. The plant
declines: the corner it was exiled to is home now, and so is the
dying. The joke is the refusal of rescue -- surrender stated flatly,
with the grievance (being moved, too late) doing the accusing.
"""

import os

LINE = (
    "Don't move me to the sunny spot now; I've made my peace "
    "with the corner and the dying."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 160
EXPECTED_LENGTH = 86


def validate(line: str) -> None:
    """Pin the exact reviewed wording and shape.

    One physical line, inside the bounty limit, and exactly 86
    characters, so any accidental edit to LINE trips an assert here
    instead of silently shipping a different joke. The extra guards
    below protect the mechanics of the gag itself: a single semicolon
    carries the turn from refusal to surrender, and the first-person
    plant voice must stay intact (the plant speaks; nobody narrates
    for it).
    """
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= MAX_LENGTH, f"entry length {len(line)} out of range"
    assert len(line) == EXPECTED_LENGTH, f"expected {EXPECTED_LENGTH} chars"
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "no leading/trailing whitespace allowed"
    assert "  " not in line, "no double spaces allowed"
    assert line.isascii(), "entry must be plain ASCII"
    assert line.endswith("."), "entry must end with a full stop"
    # No tabs or other control characters: the judge reads plain text,
    # and invisible bytes would only risk a mangled render.
    assert all(ord(ch) >= 32 and ord(ch) != 127 for ch in line), (
        "no tab or control characters allowed"
    )
    # Exactly one semicolon: refusal on the left, surrender on the
    # right. A second one would split the deadpan turn in two.
    assert line.count(";") == 1, "entry must contain exactly one semicolon"
    assert line.count(".") == 1, "entry must be a single sentence"
    # First-person plant voice: the plant refuses for itself.
    lowered = line.lower()
    assert "don't move me" in lowered, "plant must refuse being moved"
    assert "my peace" in lowered, "plant must own the surrender"


def main() -> None:
    validate(LINE)

    write_entry(LINE)


def write_entry(line: str) -> None:
    """Write the line as raw UTF-8 bytes, then verify by read-back.

    Writing bytes (not text mode) guarantees no newline translation
    and no trailing newline sneaks in: the file on disk must be the
    86 characters and nothing else, which the read-back proves
    before this function returns.
    """
    payload = line.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(payload)

    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    assert written == payload, "read-back is not byte-identical"
    assert len(written) == EXPECTED_LENGTH, "file must be exactly 86 bytes"
    assert not written.endswith(b"\n"), "no trailing newline allowed"

    print(
        f"wrote {len(line)} characters ({len(written)} bytes, "
        f"no trailing newline) to {OUTPUT_PATH}: {line!r}"
    )


if __name__ == "__main__":
    main()
