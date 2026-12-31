# RIVO Dock — Changelog

## 1.1.8 — Horizon (Public Beta)

### Added and fixed / Neu und behoben
- Open and close RIVO Stage independently on each display, or use the existing all-display group mode. Monitor-specific preferences, clock geometry, visualizer, brightness, and local backgrounds remain independent.
- Music, clock and rest display modes; muted local video, slideshow, and three local visual appearance profiles. Local image colors and smoother track transitions.
- Shared measured audio snapshots and bounded per-track media requests. Hidden or covered views suspend unnecessary rendering and polling; no fabricated beat. Background media playback and video support retained, subject to real Spotify testing.
- Preserve explicit manual update intent during an in-flight download, coalesce repeat clicks, retain signed verification and transactional installer. Keep the native Windows taskbar visible if the recovery guardian cannot start.
- Discord invite in About. Support consent and owner-only delivery paths tested in mocks; the live relay is not deployed. No bot credentials, private channel details or signing secrets included.

**Deutsch:** RIVO Stage pro Bildschirm einzeln öffnen und schließen oder alle Bildschirme gemeinsam verwenden. Eigene Hintergründe, Uhr, Visualizer, Ruhemodus und Designprofile je Bildschirm. Gemeinsame gemessene Audiodaten, weniger Arbeit für verdeckte Ansichten, verbesserte Update-Anforderung und Taskleisten-Fallback. Discord-Support bleibt bis zur Live-Prüfung deaktiviert.

### Verification / Prüfung
- QA4: Windows build, 845 regular Rust tests passed (409 app, 422 core, 14 renderer), zero failures; 62 originally ignored tests were excluded from the regular suite. Two live DWD and four read-only native Windows VM tests passed separately (56 other ignored tests remain unexecuted). 43 portable Rust tests, 4 display preference tests, 31 synthetic browser checks, 16 mocked support tests, 3 release-gate checks and 5 offline signature/release checks passed.
- Six installer smoke assertions passed, including the official 1.1.5-to-1.1.8 upgrade, profile retention, locked-file rollback, preserving an unrelated process, downgrade rejection, reinstall/hash and uninstall.
- Public Stable signing workflow [#10](https://github.com/noelpascalgross-spec/rivo-dock-downloads/actions/runs/52879117588) passed. Anonymous downloads independently verified the signed manifest at its [signing commit](https://github.com/noelpascalgross-spec/rivo-dock-downloads/commit/4f835783d960ac3550d8339ccd35fb38ebeef2a0), both Minisign signatures, the pinned unchanged public key, and both public installer downloads (17,054,515 bytes; identical SHA-256). The raw main-branch endpoint still served the older valid 1.1.7 manifest during initial verification; CDN propagation may take time.
- Real interactive Windows login/reboot, physical displays/hotplug/audio/GPU, Spotify playback/video/minimize, gaming focus, actual location permissions, live Discord channel/DM delivery and end-to-end update relaunch remain unverified. Synthetic tests are not physical performance benchmarks.
- Public Beta for Windows 11 x64; no Authenticode certificate, separate signed update manifest.
- Installer SHA-256: `228bc8be2443226a8fb6ce960a1bc85d5d1d38ac8e075f8f905868d2f2752b00`.

[Release and download](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/tag/v1.1.8)

## 1.1.7 — Refinement (Public Beta)

### Added and fixed / Neu und behoben
- Manual one-click update request even with a game/fullscreen active; verified download/retry, clearer progress and pre-update dock profile protection.
- Shared multi-display visualizer driven by measured system spectrum or player peak history; adjustable appearance, smoother background/glass effects and wider media tile.
- Adaptive load effects, process diagnostics and weather refresh improvements.
- Support relay supports independently tested Discord channel and DM delivery paths in mocks; live relay is not deployed. No bot credentials are bundled in the installer.
- Existing Stage modes and backgrounds remain available.

**Deutsch:** Ein-Klick-Update, synchronisierte Musikvisualisierung auf mehreren Bildschirmen, flüssigere Glas- und Hintergrundeffekte, Medienanzeige, Lastanpassung, Wetter und Diagnose. Discord-Zustellung ist noch nicht live.

### Verification / Prüfung
- QA3: Windows build, 840 regular Windows Rust tests passed, zero failures, 62 ignored; 37 portable Rust tests passed. 16 mocked support tests and 3 offline release checks passed. Two live DWD tests passed separately.
- Windows installer smoke passed: official 1.1.5-to-1.1.7 upgrade, profile marker retention, locked-file rollback, downgrade rejection, reinstall and uninstall. Synthetic Stage checks passed.
- Public Stable signing workflow [#9](https://github.com/noelpascalgross-spec/rivo-dock-downloads/actions/runs/52663213238) passed. Anonymous downloads independently verified the manifest at its [signing commit](https://github.com/noelpascalgross-spec/rivo-dock-downloads/commit/88d2dfe0490e6c03300b4cf18a2ce5f6993d9eac), both Minisign signatures, SHA-256 and both public installer downloads (17,013,210 bytes). The raw main-branch endpoint was still serving an older cached manifest during verification; it may take a little time to update.
- Real interactive Windows login/reboot, physical displays/audio/GPU, Spotify playback/video/minimize, gaming focus, actual location permissions, live Discord channel/DM delivery and end-to-end update relaunch remain unverified. Synthetic tests are not performance benchmarks.
- Public Beta for Windows 11 x64; no Authenticode certificate, separate signed update manifest.
- Installer SHA-256: `3bfd7da6a1da525a6740b6f98dd7d4d4dca0b8461cc3c4d42a7646f9f6893247`.

[Release and download](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/tag/v1.1.7)

## 1.1.5 — Immersive (Public Beta)

### Added and fixed / Neu und behoben
- Multi-display Stage/rest view with shared media state, per-display local image, silent video and slideshow options, and grouped exit.
- Optional visual idle mode, separate from the actual Windows lock; peak visualizers, night dimming and work/cinema profiles.
- Notification grouping, configurable activity duration and chime, open/dismiss actions, count-only activity and configurable Control Center.
- Readable Glass, system-monitoring and timer widgets, optional Stage weather and DWD district warnings (configured WarnCellID).
- Background media remains visible across dock focus settings; merged Windows media sessions. The duplicate dock microphone activity capsule is hidden by default; Windows privacy indicators are unchanged.
- Permission-based weather location, retry/status and manual city selection; no silent default city on denial.
- Settings, translations, stable token-field visibility and Control Panel search fallback corrected.
- Support ticket form with explicit consent for optional screenshots. Delivery is disabled until a support endpoint is configured; live Discord forwarding is not deployed.

### Verification / Prüfung
- QA5: Windows build, 837 regular Rust tests passed, zero failures, 62 ignored; 36 portable Rust tests passed. Eight mocked support checks and three offline release checks passed. Two live DWD tests passed separately.
- Windows installer smoke passed: official 1.1.3-to-1.1.5 upgrade, profile retention, locked-file rollback, downgrade rejection, reinstall and uninstall. Synthetic Stage checks passed.
- Public Stable signing workflow passed. Anonymous downloads independently verified the signed manifest at its signing commit, both Minisign signatures, SHA-256 and both public installer downloads (17,017,617 bytes). The raw main-branch endpoint may temporarily serve an older cached manifest.
- Real interactive Windows login/reboot, physical displays/audio/GPU, Spotify playback/video/minimize, actual location permissions, live Discord delivery and end-to-end update relaunch remain unverified. Synthetic tests are not performance benchmarks.
- Public Beta for Windows 11 x64; no Authenticode certificate, separate signed update manifest.
- Installer SHA-256: `1778f369a73f5fedbb8a5674770670a73b7405243089d2f8ca641f03157a8055`.

[Release and download](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/tag/v1.1.5)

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
