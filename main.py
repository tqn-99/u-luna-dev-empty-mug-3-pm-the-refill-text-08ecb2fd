"""Empty Mug, 3 PM: The Refill Text — make.fun text entry.

Writes one witty text message (under 159 characters) that an empty desk
coffee mug would send its owner at 3 PM, begging for an afternoon refill.
Output: entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
"""

import os

TEXT = (
    "Hi, it's your mug. 3:00 PM, Dave — our usual. "
    "Refill me in 10 minutes or I'm letting Karen use me as a pencil pot, "
    "and she sharpens over my rim."
)


def main() -> None:
    # Brief gate: 1-159 characters, UTF-8. Fail loudly rather than submit
    # an over-length message the grader would reject.
    assert 1 <= len(TEXT) <= 159, f"entry text is {len(TEXT)} chars"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
