"""One Image: The Fridge at 3 A.M. entry.

Two cherry tomatoes sumo-wrestle inside a flat onion ring on a plate,
under the fridge bulb, while an egg, a cheese wedge and a pickle cheer.
Writes the 1024x1024 PNG (815,254 bytes, under the 1 MiB gate) to
/output/entry.png, or $MAKEFUN_OUTPUT_DIR/entry.png when set.
"""

import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "fridge-sumo.png"


def entry_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"


def emit(source: Path, target: Path) -> int:
    data = source.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("fridge-sumo.png is not a PNG")
    if len(data) > 1_048_576:
        raise ValueError(f"entry.png would be {len(data)} bytes, over the 1 MiB gate")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    target.chmod(0o644)
    return len(data)


def main() -> None:
    target = entry_path()
    size = emit(SOURCE, target)
    print(f"wrote {target} ({size} bytes)")


if __name__ == "__main__":
    main()
