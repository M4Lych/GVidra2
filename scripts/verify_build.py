#!/usr/bin/env python3
"""Verify the distributable .so and .levipack without loading native code."""

from __future__ import annotations

import argparse
import json
import pathlib
import struct
import sys
import zipfile

EXPECTED = {
    "manifest.json",
    "libGVidra.so",
    "config/config.json",
    "config/config.schema.json",
}


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_elf(path: pathlib.Path) -> None:
    data = path.read_bytes()
    if len(data) < 20 or data[:4] != b"\x7fELF":
        fail("libGVidra.so is not ELF")
    if data[4:6] != b"\x02\x01":
        fail("libGVidra.so must be ELF64 little-endian")
    if struct.unpack_from("<H", data, 16)[0] != 3:
        fail("libGVidra.so must be ET_DYN")
    if struct.unpack_from("<H", data, 18)[0] != 183:
        fail("libGVidra.so must target AArch64")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dist-dir", type=pathlib.Path, default=pathlib.Path("dist/arm64-v8a"))
    args = parser.parse_args()
    dist = args.dist_dir

    library = dist / "libGVidra.so"
    archive = dist / "GVidra.levipack"
    for path in (library, archive):
        if not path.is_file():
            fail(f"missing output: {path}")
    check_elf(library)

    with zipfile.ZipFile(archive, "r") as package:
        names = set(package.namelist())
        if names != EXPECTED:
            fail(f"archive layout mismatch: {sorted(names)}")
        for name in names:
            pure = pathlib.PurePosixPath(name)
            if pure.is_absolute() or ".." in pure.parts or "\\" in name:
                fail(f"unsafe archive path: {name}")
        manifest = json.loads(package.read("manifest.json"))
        config = json.loads(package.read("config/config.json"))
        schema = json.loads(package.read("config/config.schema.json"))

    if manifest.get("entry") != "libGVidra.so":
        fail("manifest entry does not match the library filename")
    if config.get("render", {}).get("enabled") is not False:
        fail("bootstrap package unexpectedly enables rendering")
    if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
        fail("unexpected config schema version")

    print("Build outputs verified.")
    print(f"  Shared library: {library} ({library.stat().st_size:,} bytes)")
    print(f"  LeviPack:       {archive} ({archive.stat().st_size:,} bytes)")
    print("  Runtime state:  bootstrap only; video renderer remains disabled")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
