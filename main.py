#!/usr/bin/env python3
"""Caught Red-Pawed: write the guilty-dog Christmas picture to /output/entry.png.

The picture (guilty-dog.jpg, 1024x1024 JPEG) shows a golden dog in a paper
crown frozen beside a ruined Christmas dinner -- toppled turkey, scattered
sprouts and peas, cranberry sauce and gravy smeared over its muzzle and
paws -- staring at the camera with wide, fake-innocent eyes.
"""
import hashlib
import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "guilty-dog.jpg"
MAX_BYTES = 1_048_576  # 1 MiB gate limit


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Return (width, height) parsed from JPEG SOF markers."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG (missing SOI marker)")
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # start of frame
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + length
    raise ValueError("no JPEG frame header found")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = SOURCE.read_bytes()
    width, height = jpeg_size(data)
    assert (width, height) == (1024, 1024), f"expected 1024x1024, got {width}x{height}"
    assert 0 < len(data) <= MAX_BYTES, f"size {len(data)} outside gate limit"
    assert data[-2:] == b"\xff\xd9", "truncated JPEG (missing EOI marker)"
    dest = out_dir / "entry.png"
    # Write atomically via a temp file so a judge never reads a partial image.
    tmp = out_dir / ".entry.png.tmp"
    shutil.copyfile(SOURCE, tmp)
    tmp.replace(dest)
    written = dest.read_bytes()
    assert written == data, "copied file differs from source"
    digest = hashlib.sha256(written).hexdigest()
    print(f"OK entry.png {width}x{height} JPEG {len(written)} bytes sha256={digest}")


if __name__ == "__main__":
    main()
