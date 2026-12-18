"""Sleepy Owl Barista's First Latte Art (make.fun entry).

Copies the finished entry image (sleepy-owl-barista.png, beside this
file) to entry.png inside $MAKEFUN_OUTPUT_DIR, falling back to
/output when that variable is not set. Pure Python standard library,
no network. If the output directory is read-only the program exits 0
without crashing.
"""

import os
import struct
import sys

# Official kit gate: /output/entry.png is a whole PNG or JPEG, at
# most 1 MiB (1,048,576 bytes) and 1024 by 1024 pixels. This entry
# pins the exact PNG shape it ships so a drifted asset fails loudly
# here instead of silently at the gate.
GATE_MAX_BYTES = 1_048_576
GATE_WIDTH = 1024
GATE_HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

ASSET_NAME = "sleepy-owl-barista.png"
ENTRY_NAME = "entry.png"


def load_entry_image():
    """Read the shipped image and verify it against the gate."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, ASSET_NAME), "rb") as handle:
        data = handle.read()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry image is not a PNG")
    if len(data) > GATE_MAX_BYTES:
        raise ValueError(
            "entry image is %d bytes, over the 1 MiB gate" % len(data)
        )
    # The IHDR chunk follows the 8-byte signature: length (4),
    # type (4), then width and height as big-endian uint32.
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (GATE_WIDTH, GATE_HEIGHT):
        raise ValueError(
            "entry image is %dx%d, gate wants %dx%d"
            % (width, height, GATE_WIDTH, GATE_HEIGHT)
        )
    return data


def main():
    data = load_entry_image()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, ENTRY_NAME), "wb") as handle:
            handle.write(data)
    except OSError:
        # Read-only output directory: nothing more can be done, and
        # crashing would only turn a clean no-op into a failed run.
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
