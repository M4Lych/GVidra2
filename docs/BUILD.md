# Build guide

## GitHub Actions (recommended)

Push the project to GitHub and open **Actions → Android ARM64 Build**. The workflow installs the pinned Android NDK, configures CMake, builds the `arm64-v8a` target, packages the `.levipack`, and validates the outputs.

No Android NDK installation is required on the phone when using GitHub Actions.

## Local Linux or Termux build

Required tools:

- Android NDK with `build/cmake/android.toolchain.cmake`
- CMake 3.22 or newer
- Ninja
- Python 3
- Git and network access (CMake FetchContent retrieves Preloader and its pinned dependencies)

Set the NDK path, then configure:

```sh
export ANDROID_NDK_HOME="$HOME/Android/Sdk/ndk/28.2.13676358"
cmake -S . -B build/android-arm64 -G Ninja \
  -DCMAKE_TOOLCHAIN_FILE="$ANDROID_NDK_HOME/build/cmake/android.toolchain.cmake" \
  -DANDROID_ABI=arm64-v8a \
  -DANDROID_PLATFORM=android-28 \
  -DCMAKE_BUILD_TYPE=Release
```

Build and package:

```sh
cmake --build build/android-arm64 --parallel 1
python scripts/package_levipack.py --build-dir build/android-arm64 --dist-dir dist/arm64-v8a
python scripts/verify_build.py --dist-dir dist/arm64-v8a
```

Use `--parallel 1` on lower-memory devices. On a phone, the GitHub Actions route is recommended because compiling Preloader and its dependencies locally may be memory- and storage-intensive.

## Important build notes

- `ANDROID_PLATFORM=android-28` is the native API target used by this scaffold; it is not a guarantee that every phone/launcher combination is compatible.
- The CMake project downloads Preloader Android `0.2.3` public headers and `fmt` headers at configure time. It does not build, link, or package the Preloader runtime library.
- The workflow artifact is a build output, not proof that the mod has been tested inside Minecraft.
