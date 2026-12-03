#!/usr/bin/env python3
"""Decompress ZBIC NSO segments into sidecar files the runtime loader can read.

Resort's `main` segments use ZBIC (the Switch 22.0.0+ zstd variant) instead of
LZ4. The loader cannot decode ZBIC itself yet, so setup runs this once: for
every NSO in the ExeFS folder with ZBIC segments it writes
`<module>.zbic-segments.bin` beside it (magic NSSRSEG1, three u32 raw sizes,
then the raw segment bytes). Non-ZBIC modules are left alone.

Usage: py tools/nssr_unpack_zbic.py --exefs <exefs folder>
"""
import argparse
import struct
import sys
from pathlib import Path

import zbic


def unpack(path: Path) -> bool:
    raw = path.read_bytes()
    if len(raw) < 0x100 or raw[:4] != b"NSO0":
        return False
    flags = struct.unpack_from("<I", raw, 0xC)[0]
    sizes = []
    chunks = []
    found = False
    for i in range(3):
        file_off, _mem_off, size = struct.unpack_from("<III", raw, 0x10 + i * 0x10)
        csize = struct.unpack_from("<I", raw, 0x60 + i * 4)[0]
        seg = raw[file_off : file_off + csize]
        if (flags >> i) & 1 and seg[:4] == b"ZBIC":
            data = zbic.decompress(seg)
            if len(data) != size:
                sys.exit(f"{path.name} segment {i}: decompressed {len(data)} bytes, header says {size}")
            sizes.append(size)
            chunks.append(data)
            found = True
        else:
            sizes.append(0)
    if not found:
        return False
    out = path.with_name(path.name + ".zbic-segments.bin")
    out.write_bytes(b"NSSRSEG1" + struct.pack("<III", *sizes) + b"".join(chunks))
    print(f"{path.name}: ZBIC segments {sizes} -> {out.name} ({out.stat().st_size} bytes)")
    return True


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--exefs", required=True)
    args = ap.parse_args()
    exefs = Path(args.exefs)
    done = [p.name for p in sorted(exefs.iterdir()) if p.is_file() and unpack(p)]
    print("ZBIC sidecars written for:", ", ".join(done) if done else "none (no ZBIC segments found)")


if __name__ == "__main__":
    main()
