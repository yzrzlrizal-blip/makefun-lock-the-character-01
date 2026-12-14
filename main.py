"""Five identity anchors, repeated verbatim in every single shot.

The dense character-lock formula is committed as entry.txt. This
script prints it unchanged and, when MAKEFUN_OUTPUT_DIR is set,
copies those exact bytes into the grader folder for judging.
"""

import os
import sys
from pathlib import Path

# Gate: the whole reusable formula must fit in 1000 characters.
ANCHOR_CAP = 1000
ANCHOR_FILE = "entry.txt"


def anchor_bytes() -> bytes:
    """Read the formula from the folder holding this script."""
    anchor_home = Path(__file__).resolve().parent
    return (anchor_home / ANCHOR_FILE).read_bytes()


def anchor_checked(raw_bytes: bytes) -> str:
    """Make sure the formula is present and inside the cap."""
    formula = raw_bytes.decode("utf-8")
    if formula.strip() == "":
        raise ValueError("character formula file is empty")
    if len(formula) > ANCHOR_CAP:
        raise ValueError(f"formula runs {len(formula)} chars")
    return formula


def anchor_deliver(raw_bytes: bytes) -> None:
    """Write the untouched formula into the output folder if named."""
    render_output = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if render_output:
        frame_landing = Path(render_output) / ANCHOR_FILE
        frame_landing.parent.mkdir(parents=True, exist_ok=True)
        frame_landing.write_bytes(raw_bytes)


def anchor_main() -> int:
    """Validate, deliver, and present the character-lock formula."""
    payload = anchor_bytes()
    formula = anchor_checked(payload)
    anchor_deliver(payload)
    # Display newline only; the anchor formula stays byte-identical.
    sys.stdout.write(formula.rstrip("\n") + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(anchor_main())
