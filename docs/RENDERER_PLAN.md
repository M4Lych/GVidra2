# Renderer integration plan

## Current decision

Renderer integration is disabled. The repository does not currently register any Minecraft render hook, patch a game function, or call a guessed memory offset.

## Required evidence before enabling rendering

1. Identify the exact Minecraft package/build being tested and preserve its binary/build fingerprint.
2. Confirm a documented or independently reproducible render callback for that exact build.
3. Determine the callback thread and the active EGL/GLES context at the callback boundary.
4. Verify hook registration, unregistration, and failure behavior without relying on stale offsets.
5. Confirm that the callback is reached only for the intended main-menu scene and is not called after unload.
6. Test that disabling/unloading GVidra releases every resource and restores original behavior.

## Intended media pipeline (not implemented)

The planned architecture is:

`media file → Android decoder → Surface/SurfaceTexture → GL texture update on owning render thread → background draw → original UI composition`

`SurfaceTexture.updateTexImage` must execute while the GL context that owns its texture is current. A decoder callback thread is not automatically a valid rendering thread. The integration must use a verified render-thread handoff and must not block the game's render loop.

## Fail-closed requirements

- Video playback stays disabled unless the required runtime callback is positively verified.
- Unknown Minecraft builds must not receive guessed offsets or signatures.
- Missing video files, decoder failures, EGL context loss, or invalid frames must fall back to the original Minecraft background.
- Decoder dimensions and frame rate must be bounded by validated device capability and user settings.
- All hooks and GL resources must be removed/released on disable and unload.

## Test matrix still required

- Clean load and unload without a video file.
- Unsupported build detection.
- Main menu enter/exit and repeated menu transitions.
- Pause/resume and app background/foreground transitions.
- EGL context loss/recreation.
- Repeated enable/disable cycles.
- Low-memory behavior on a device with limited RAM.
