"""Write a dog's two-star complaint about its owner's laundry habit."""

import os
import tempfile
from pathlib import Path


ENTRY_LINE = "★★☆☆☆ You keep washing my sock wife."


def write_entry() -> Path:
    if not ENTRY_LINE.strip():
        raise ValueError("The review must not be blank")
    if len(ENTRY_LINE.splitlines()) != 1 or any(
        character in ENTRY_LINE for character in "\r\n"
    ):
        raise ValueError("The review must occupy one line")
    if len(ENTRY_LINE) > 199:
        raise ValueError("The review exceeds 199 characters")

    payload = ENTRY_LINE.encode("utf-8")
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is not None:
        directory = Path(configured)
        directory.mkdir(parents=True, exist_ok=True)
        destination = directory / "entry.txt"
        destination.write_bytes(payload)
        return destination

    for directory in (Path("/output"), Path("out")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            destination = directory / "entry.txt"
            destination.write_bytes(payload)
            return destination
        except OSError:
            continue

    destination = Path(tempfile.mkdtemp(prefix="makefun-dog-")) / "entry.txt"
    destination.write_bytes(payload)
    return destination


if __name__ == "__main__":
    write_entry()
