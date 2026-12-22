# GVidra

**GVidra** is an experimental Android ARM64 native-mod project for LeviLauncher. Its long-term goal is to provide a configurable video background for Minecraft Bedrock Edition.

> **Current status: bootstrap scaffold only.** This repository builds a minimal Preloader lifecycle mod. It does **not** decode video, create a `SurfaceTexture`, render a background, or install a Minecraft render hook. Those features remain disabled until a render callback is verified for the exact Minecraft build being targeted.

## Current target

- Platform: Android
- ABI: `arm64-v8a`
- Native language: C++20
- Build system: CMake + Android NDK
- Mod loader API: Preloader Android SDK `0.2.3`
- Initial compatibility investigation target: Minecraft Bedrock `1.26.70`
- Package format: `.levipack`

The initial target is a development target, not a claim of tested compatibility. The produced library must be tested with the matching LeviLauncher and Minecraft build before being described as supported.

## What the first build does

1. Exports the Preloader C++ lifecycle entry point with `PL_REGISTER_MOD`.
2. Creates the mod config directory if needed.
3. Ensures a default `config/config.json` exists.
4. Logs load, enable, disable, and unload lifecycle events.
5. Builds an AArch64 ELF shared library and validates the package layout.

Video and rendering are deliberately disabled in this bootstrap milestone.

## Build automatically on GitHub

The repository includes `.github/workflows/android-build.yml`. On push, pull request, or manual dispatch, GitHub Actions:

1. Installs Android NDK `28.2.13676358`.
2. Downloads the Preloader Android `0.2.3` public headers and the required `fmt` headers. The Preloader runtime itself is not built, linked, or bundled.
3. Cross-compiles for `arm64-v8a` with Android API 28 as the native minimum target for this build.
4. Creates `GVidra.levipack` and `libGVidra.so`.
5. Checks the ELF architecture and archive contents.
6. Uploads the output as a workflow artifact.

### Download the result

Open the repository's **Actions** tab, select the newest successful **Android ARM64 Build** run, then download the artifact named `GVidra-arm64-v8a-...`.

The `.levipack` archive has a flat root:

```text
GVidra.levipack
├── manifest.json
├── libGVidra.so
└── config/
    ├── config.json
    └── config.schema.json
```

## Create the repository from this starter package

1. Create a new GitHub repository named `GVidra`. For the first upload, leave **Add a README**, **.gitignore**, and **license** unchecked because those files are already included here.
2. Extract this starter ZIP on your Android phone.
3. In Termux, install the basic Git tools if needed:

   ```sh
   pkg update
   pkg install git unzip
   ```

4. Enter the extracted `GVidra-GitHub-Starter` directory and initialize/push it:

   ```sh
   cd ~/storage/downloads/GVidra-GitHub-Starter
   git init -b main
   git add .
   git commit -m "Initial GVidra Android native mod scaffold"
   git remote add origin https://github.com/YOUR_USERNAME/GVidra.git
   git push -u origin main
   ```

   Replace `YOUR_USERNAME` with your GitHub username. If Git asks for credentials, authenticate directly in Termux using GitHub's supported HTTPS authentication flow. **Never paste a password or access token into this chat or commit it into the repository.**

5. Open the repository's **Actions** tab and check the first workflow run.

## Local source checks

These checks require Python 3 and no extra Python packages:

```sh
python scripts/check_source.py
```

The native build itself requires Android NDK, CMake 3.22+, and Ninja. See [`docs/BUILD.md`](docs/BUILD.md).

## Project layout

```text
GVidra/
├── .github/workflows/android-build.yml
├── config/
│   ├── config.json
│   └── config.schema.json
├── docs/
├── scripts/
├── src/GVidra.cpp
├── tests/
├── CMakeLists.txt
├── LICENSE
├── manifest.json
└── README.md
```

## Licensing and dependencies

The MIT license in this repository applies only to original GVidra-authored files. Preloader Android public headers are fetched externally at build time and are not copied into this repository or `.levipack`. At the time this scaffold was prepared, the upstream `0.2.3` tag did not expose a root `LICENSE` or `LICENSE.md` file through GitHub; its licensing status therefore remains unresolved. Obtain explicit license clarification from the upstream maintainers before publicly distributing a build that depends on those headers. The `fmt` headers are also retrieved from their upstream project; review their MIT license and notices before distribution. Minecraft and LeviLauncher are separate projects with their own terms.

## Contributions

Please open an issue before proposing a Minecraft-specific hook, offset, signature, or patch. GVidra must fail closed when the runtime version or required render callback cannot be verified. No arbitrary memory offsets should be enabled by default.
