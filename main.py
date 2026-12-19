"""Write the smart fridge's family group chat message."""

import os
from pathlib import Path


MESSAGE = (
    "It's 2 AM and you've opened me for the fourth time to stand in my light "
    "like a moth with a mortgage."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(MESSAGE.encode("utf-8"))


if __name__ == "__main__":
    main()
