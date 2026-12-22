# Development status

## Implemented in this starter scaffold

- [x] CMake Android cross-compilation project
- [x] `arm64-v8a` ABI guard
- [x] Preloader Android `0.2.3` build-time dependency declaration
- [x] Native mod lifecycle registration via `PL_REGISTER_MOD`
- [x] Default config file bootstrap
- [x] GitHub Actions build workflow
- [x] Flat-root `.levipack` packager
- [x] ELF64/AArch64 and archive-layout checks

## Not implemented

- [ ] Video file picker or media import flow
- [ ] Video decoder / MediaCodec integration
- [ ] `SurfaceTexture` lifecycle and GL texture management
- [ ] Verified Minecraft main-menu render callback
- [ ] Render-thread dispatch and context-loss recovery
- [ ] Frame pacing, pause/resume, and decoder resource limits
- [ ] In-game visual testing on Minecraft Bedrock `1.26.70`

The current source is deliberately a lifecycle/bootstrap mod. A successful CI build must not be described as a working video-background release.
