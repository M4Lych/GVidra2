# Third-party components and attribution

## Preloader Android SDK headers

- Upstream: https://github.com/LiteLDev/preloader-android
- Reference: tag `0.2.3`
- Use: public C++ mod lifecycle declarations and registration macro at build time.
- Handling: the CMake build fetches the public headers into its build directory. It does not copy the SDK into this repository, compile the Preloader runtime, link `libpreloader.so`, or put a Preloader binary into the `.levipack`.

**License status is unresolved.** While preparing this scaffold, the GitHub Contents API returned `404 Not Found` for both `LICENSE` and `LICENSE.md` at tag `0.2.3`. This does not prove that no license terms exist elsewhere, but it means this project cannot assert that the SDK headers are licensed for unrestricted public reuse. Obtain explicit written license clarification from the upstream maintainers before publishing GVidra builds for public use. Do not assume that a publicly accessible repository automatically grants redistribution or derivative-work rights.

## fmt headers

- Upstream: https://github.com/fmtlib/fmt
- Reference: tag `11.2.0`
- Use: transitive include requirement of Preloader's public `Logger.hpp`. GVidra currently uses Android's native logger and does not call fmt formatting functions.
- License: upstream fmt project publishes an MIT license; review the exact upstream notice before any redistribution that includes fmt material.

## LeviLauncher

GVidra targets LeviLauncher's Android native-mod loading environment. LeviLauncher is a separate project maintained by LiteLDev/LeviMC and is not included in this repository.

## Minecraft Bedrock Edition

Minecraft is proprietary software from Mojang/Microsoft. No Minecraft APK, game asset, or proprietary binary is included here. Users need their own legitimate installation and must follow the relevant terms.

## GVidra code

The MIT license applies only to original GVidra-authored files in this repository.
