# RIVO Dock — Changelog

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
