# Compatibility notes

| Item | Current setting | Validation state |
|---|---|---|
| Android ABI | `arm64-v8a` | Enforced by CMake; output still needs runtime testing |
| Native API target | Android API 28 | Build configuration only |
| Preloader SDK | `0.2.3` | Pinned build dependency; launcher integration not yet device-tested |
| Minecraft target | Bedrock `1.26.70` | Investigation target; not yet verified |
| Video renderer | Disabled | Not implemented |

Do not infer compatibility from the manifest's `minecraft_versions` field or from a successful linker result. Compatibility must be verified against the exact launcher and game binaries on a test device.
