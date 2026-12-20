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


def main() -> None:
    # Pin the exact reviewed wording: one physical line, inside the
    # bounty limit, and exactly 86 characters, so any accidental edit
    # to LINE trips an assert here instead of silently shipping.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= MAX_LENGTH, f"entry length {len(LINE)} out of range"
    assert len(LINE) == EXPECTED_LENGTH, f"expected {EXPECTED_LENGTH} chars"
    assert LINE.strip(), "entry must not be only whitespace"
    assert LINE == LINE.strip(), "no leading/trailing whitespace allowed"
    assert "  " not in LINE, "no double spaces allowed"
    assert LINE.isascii(), "entry must be plain ASCII"
    assert LINE.endswith("."), "entry must end with a full stop"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(LINE.encode("utf-8"))

    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    assert written == LINE.encode("utf-8"), "read-back is not byte-identical"
    assert not written.endswith(b"\n"), "no trailing newline allowed"

    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
