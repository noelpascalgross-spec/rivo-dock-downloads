# RIVO Dock — Changelog

## 1.1.3 — Recovery Guard / Sync Experience (Public Beta)

Includes all 1.1.2 changes; no separate 1.1.2 public release.

### Added / Neu
- Dock weather tile and optional Windows location; manual city selection remains available.
- Shared measured system-audio FFT for all docks, independent of the Spotify window's monitor.
- Local Stage images, silent local videos and slideshows per screen; visual profiles and materials.
- Recovery Guard: bounded restart attempts after an unexpected exit (3/6/12 seconds), with restart-loop and intentional-stop protection.
- Existing media controls and Stage options remain; direct Spotify Canvas/video behavior on real hardware is not verified.

### Verification / Prüfung
- Windows CI: successful Windows build, 118 passing Rust tests, including native, audio-source and recovery policy/event tests; synthetic Stage browser checks passed.
- Windows installer smoke checks passed: official 1.1.1-to-1.1.3 upgrade, profile preservation, downgrade refusal, reinstall and uninstall.
- Public Stable signing workflow passed. Anonymous downloads of the manifest at its signing commit, the feed installer and the release installer independently verified both Minisign signatures, SHA-256 and size (16,852,027 bytes). The raw main-branch endpoint may temporarily serve an older cached manifest.
- Real interactive Windows login/reboot/crash recovery, Spotify playback/video, physical multi-monitor audio/GPU performance and actual automatic update relaunch on a user's desktop remain unverified. Synthetic tests are not performance benchmarks. This is a Public Beta.
- The installer has no Authenticode certificate; the signed update manifest is separate.
- Installer SHA-256: `202111fed87831f1c30ab218fb7045a237aa5bec3ecdc7445b0e0718ea04a3e7`.

[Release and download](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/tag/v1.1.3)

## 1.1.1 — Public Beta

### Added / Neu
- Local image backgrounds for Stage, with image fit, cinema, clock and history controls.
- Lokale Bilder im Musikmodus; Bilddarstellung, Kino, Uhr und Verlauf einstellbar.

### Preserved / Beibehalten
- Existing Spotify video mode remains the default; preferences persist and users can switch back to video.
- Der bestehende Spotify-Videomodus bleibt die Standardeinstellung; eigene Einstellungen werden gespeichert.

### Verification / Prüfung
- Windows CI: successful build, 91 Rust tests (26 portable, 63 targeted native, 2 audio-source), 8 synthetic Stage checks and installer upgrade/reinstall/uninstall checks passed.
- Public installer: 16,730,183 bytes; SHA-256 `74b34d144d6ba108ddb81b5f7581f5603dda4c7317bde465bbe98847e0f2dc79`. The signed manifest at the signing commit and both public installer downloads were independently verified without a token.
- Public Beta: real interactive Windows login/restart, Spotify playback/video, physical GPU/audio performance and actual automatic update/relaunch on a user's PC remain unverified. No Authenticode certificate; Minisign manifest verification remains enabled.
- Die interaktiven Windows-, Spotify-, Hardware- und automatischen Update-Tests am echten PC stehen noch aus.

[Release and download](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/tag/v1.1.1)
