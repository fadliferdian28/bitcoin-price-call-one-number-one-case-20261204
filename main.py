#!/usr/bin/env python3
"""Write the Bitcoin price-call forecast to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import hashlib
import os

ENTRY = (
    "BTC $53,100 at 21:00 WIB Sat 5 Dec 2026. The $51,289 two-day low "
    "and Dec 3 $50,923 wick held; a bounce should reach the 23.6% retrace "
    "(~$53.1k), still capped by the broken $59.6k shelf. A close below "
    "$50,923 voids it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    with open(path, "rb") as fh:
        readback = fh.read()
    assert readback == data, "read-back does not match written entry"
    assert readback.decode("utf-8") == ENTRY, "read-back is not valid UTF-8"
    assert 1 <= len(readback) <= 280, "entry length out of bounds"
    digest = hashlib.sha256(readback).hexdigest()
    assert digest == hashlib.sha256(data).hexdigest(), "sha mismatch"
    print("entry.txt bytes=%d sha256=%s" % (len(readback), digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
