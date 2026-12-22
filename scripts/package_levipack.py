#!/usr/bin/env python3
"""Package the built ARM64 native mod into a flat-root .levipack ZIP archive."""

from __future__ import annotations

import argparse
import json
import pathlib
import shutil
import struct
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
EXPECTED_SO = "libGVidra.so"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def assert_arm64_elf(path: pathlib.Path) -> None:
    data = path.read_bytes()
    if len(data) < 20 or data[:4] != b"\x7fELF":
        fail(f"not an ELF shared library: {path}")
    if data[4] != 2:
        fail("expected ELF64 (EI_CLASS=2)")
    if data[5] != 1:
        fail("expected little-endian ELF (EI_DATA=1)")
    machine = struct.unpack_from("<H", data, 18)[0]
    if machine != 183:
        fail(f"expected AArch64 ELF machine 183, got {machine}")
    elf_type = struct.unpack_from("<H", data, 16)[0]
    if elf_type != 3:
        fail(f"expected ELF shared object (ET_DYN=3), got {elf_type}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--build-dir", type=pathlib.Path, default=ROOT / "build/android-arm64")
    parser.add_argument("--dist-dir", type=pathlib.Path, default=ROOT / "dist/arm64-v8a")
    args = parser.parse_args()

    library = args.build_dir / "out/arm64-v8a" / EXPECTED_SO
    if not library.is_file():
        fail(f"compiled library not found: {library}")
    assert_arm64_elf(library)

    manifest_path = ROOT / "manifest.json"
    config_dir = ROOT / "config"
    for required in (manifest_path, config_dir / "config.json", config_dir / "config.schema.json"):
        if not required.is_file():
            fail(f"missing package file: {required.relative_to(ROOT)}")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("entry") != EXPECTED_SO or manifest.get("type") != "preload-native":
        fail("manifest does not match the GVidra native entry point")

    dist_dir = args.dist_dir.resolve()
    dist_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(library, dist_dir / EXPECTED_SO)
    stage = dist_dir / "GVidra"
    if stage.exists():
        shutil.rmtree(stage)
    (stage / "config").mkdir(parents=True, exist_ok=True)
    shutil.copy2(manifest_path, stage / "manifest.json")
    shutil.copy2(library, stage / EXPECTED_SO)
    shutil.copy2(config_dir / "config.json", stage / "config/config.json")
    shutil.copy2(config_dir / "config.schema.json", stage / "config/config.schema.json")

    archive = dist_dir / "GVidra.levipack"
    archive.parent.mkdir(parents=True, exist_ok=True)
    if archive.exists():
        archive.unlink()
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as package:
        for file_path in sorted(stage.rglob("*")):
            if file_path.is_symlink():
                fail(f"refusing symlink in package: {file_path}")
            if file_path.is_file():
                package.write(file_path, file_path.relative_to(stage).as_posix())

    with zipfile.ZipFile(archive, "r") as package:
        names = set(package.namelist())
    expected = {
        "manifest.json",
        EXPECTED_SO,
        "config/config.json",
        "config/config.schema.json",
    }
    if names != expected:
        fail(f"unexpected package entries: {sorted(names)}")

    print(f"Created: {archive}")
    print("Package root entries:")
    for name in sorted(names):
        print(f"  {name}")
    print("ELF validation: AArch64 / ELF64 / shared object")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
