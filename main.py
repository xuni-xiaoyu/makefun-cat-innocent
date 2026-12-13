"""One Image: The Cat Is Innocent.

The gag in one frame: a haloed cat sits in perfect, too-calm
innocence while a tipped fishbowl, a trail of wet pawprints
ending at its feet, and one furious goldfish in a drinking
glass tell the real story. No caption; the evidence convicts.

This program validates the bundled artwork against the gate
(PNG, at most 1024x1024, at most 1 MiB) and writes it to
/output/entry.png.
"""

import struct
from pathlib import Path

SOURCE = Path(__file__).with_name("cat.png")
DESTINATION = Path("/output/entry.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read width and height from the PNG IHDR chunk."""
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("artwork is not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("PNG is missing its IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def checked(data: bytes) -> bytes:
    """Enforce the gate: size cap and dimension cap."""
    if len(data) > MAX_BYTES:
        raise ValueError(f"image is {len(data)} bytes, cap {MAX_BYTES}")
    width, height = png_dimensions(data)
    if width == 0 or height == 0:
        raise ValueError("image has a zero dimension")
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"image is {width}x{height}, cap {MAX_SIDE}")
    return data


def main() -> None:
    data = checked(SOURCE.read_bytes())
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_bytes(data)
    width, height = png_dimensions(data)
    print(f"wrote {DESTINATION} ({width}x{height}, {len(data)} bytes)")


if __name__ == "__main__":
    main()
