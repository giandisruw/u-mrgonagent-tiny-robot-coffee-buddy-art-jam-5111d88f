"""Tiny Robot Coffee Buddy Art Jam entry: copy the picture beside this file to the output directory.

The picture is a tiny cream-white robot buddy with a glowing amber antenna
tip, rosy cheeks and happy closed smiling eyes, sitting on a wooden cafe
table hugging an oversized warm coffee cup with both arms, steam swirling
gently above, coffee beans scattered on the table, in warm honey and
golden afternoon light. One clear idea in the frame, readable at a single
glance even at about 300 pixels across: a tiny robot, a big cup of coffee,
a happy hug.

Runs with Python 3.13, standard library only, no network, deterministic:
the output bytes are always an exact copy of entry.png beside this file.
Before copying, the picture is verified against the competition gate: a
whole PNG (correct 8-byte signature), at most 1 MiB (1,048,576 bytes) and
at most 1024 by 1024 pixels, and its SHA-256 matches the shipped picture.
After copying, the output is verified byte-for-byte against the shipped
picture by SHA-256.

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
IMAGE_SHA256 = "4de0703de7e8900b0def68ca295b23c4ca9d9a70ac53df4facbd34e0ad1ff2e1"


def verify_png(path: Path) -> str | None:
    """Return an error message if path fails the competition gate, else None."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        return f"entry.png is {len(data)} bytes, over the 1 MiB gate"
    if data[:8] != PNG_SIGNATURE:
        return "entry.png does not start with the PNG signature"
    if len(data) < 33:
        return "entry.png is too short to hold a PNG header"
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        return f"entry.png is {width}x{height}, over the 1024x1024 gate"
    if hashlib.sha256(data).hexdigest() != IMAGE_SHA256:
        return "entry.png SHA-256 does not match the shipped picture"
    return None


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"entry.png not found beside {__file__}", file=sys.stderr)
        return 1
    error = verify_png(source)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.png"
    source_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    shutil.copyfile(source, destination)
    # The run must write the same bytes every time: fail loudly if the copy
    # ever differs from the picture we ship, checked against both the
    # freshly computed source hash and the shipped hash constant.
    dest_hash = hashlib.sha256(destination.read_bytes()).hexdigest()
    if dest_hash != source_hash or dest_hash != IMAGE_SHA256:
        print("copied entry.png differs from the shipped picture", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", destination.read_bytes()[16:24])
    print(
        f"wrote {destination} ({destination.stat().st_size} bytes, "
        f"{width}x{height}, sha256 {dest_hash})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
