#!/usr/bin/env python3
"""Fast checks for GVidra source metadata; no third-party Python packages needed."""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> int:
    required = [
        ROOT / "CMakeLists.txt",
        ROOT / "src/GVidra.cpp",
        ROOT / "manifest.json",
        ROOT / "config/config.json",
        ROOT / "config/config.schema.json",
        ROOT / ".github/workflows/android-build.yml",
    ]
    for path in required:
        if not path.is_file():
            fail(f"missing required file: {path.relative_to(ROOT)}")

    try:
        manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
        config = json.loads((ROOT / "config/config.json").read_text(encoding="utf-8"))
        schema = json.loads((ROOT / "config/config.schema.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"invalid JSON: {exc}")

    if manifest.get("type") != "preload-native":
        fail("manifest.type must be preload-native")
    if manifest.get("entry") != "libGVidra.so":
        fail("manifest.entry must be libGVidra.so")
    if not manifest.get("version"):
        fail("manifest.version is missing")
    if config.get("schemaVersion") != 1:
        fail("config.schemaVersion must equal 1")
    if config.get("video", {}).get("enabled") is not False:
        fail("video must remain disabled in bootstrap config")
    if config.get("render", {}).get("enabled") is not False:
        fail("render must remain disabled in bootstrap config")
    if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
        fail("config schema must declare JSON Schema 2020-12")

    source = (ROOT / "src/GVidra.cpp").read_text(encoding="utf-8")
    for token in ("PL_REGISTER_MOD", "load(", "enable(", "disable(", "unload("):
        if token not in source:
            fail(f"native lifecycle source is missing {token!r}")
    if "GVIDRA_RENDERER_ENABLED=0" not in (ROOT / "CMakeLists.txt").read_text(encoding="utf-8"):
        fail("renderer must be explicitly disabled in bootstrap CMake config")

    print("Source checks passed.")
    print("Note: these checks validate project metadata, not Minecraft runtime compatibility.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
