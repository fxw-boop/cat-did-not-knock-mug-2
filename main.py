"""The Cat Clearly Did Not Knock Over That Mug — make.fun entry.

Writes one square picture (1024x1024 JPEG) to /output/entry.png:
a black-and-white cat sitting calmly beside a knocked-over blue
coffee mug, coffee spilled, one guilty paw print in front.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "cat.jpg")
OUTPUT = "/output/entry.png"
MAX_BYTES = 1024 * 1024
EXPECTED = (1024, 1024)


def jpeg_size(data):
    """Return (width, height) parsed from JPEG SOF markers."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("picture is not a JPEG")
    pos = 2
    while pos < len(data) - 9:
        if data[pos] != 0xFF:
            pos += 1
            continue
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        pos += 2 + length
    raise ValueError("no JPEG frame header found")


def main():
    if not os.path.isfile(PICTURE):
        raise FileNotFoundError(f"shipped picture missing: {PICTURE}")
    with open(PICTURE, "rb") as fh:
        data = fh.read()
    assert len(data) <= MAX_BYTES, "picture over 1 MiB gate"
    assert jpeg_size(data) == EXPECTED, "picture is not 1024x1024"
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(PICTURE, OUTPUT)
    print(f"wrote {OUTPUT}: {len(data)} bytes, 1024x1024 JPEG")


if __name__ == "__main__":
    main()
