# RIVO Dock — Public Beta 1.1.8

RIVO Dock is a customizable Windows desktop dock written in Rust. It combines dark glass materials, a mouse-edge reveal, running app shortcuts, Windows media controls and the RIVO Studio settings.

> **Public beta for Windows 11 x64.** Not a finished production release. The interactive desktop, restart, Spotify and actual automatic-download/relaunch tests on a real desktop are still pending. Please use the beta with that in mind.

## Download

[Official GitHub Beta Release](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/tag/v1.1.8)


[Download RIVO Dock 1.1.8 (Windows x64, EXE)](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/download/v1.1.8/RIVO_Dock_1.1.8_x64-setup.exe)

SHA-256: `228bc8be2443226a8fb6ce960a1bc85d5d1d38ac8e075f8f905868d2f2752b00`

Installation is per user; a clean interactive installation can start RIVO Dock with Windows taskbar replacement, mouse-edge auto-hide, and login autostart. Existing RIVO settings are preserved. Windows may show an unknown-publisher or SmartScreen warning because the installer has **no Authenticode certificate**; RIVO's update signature is a separate mechanism. Verify the source and checksum. Do not ignore unexpected warnings.

## 1.1.8 — Horizon

- Open and close RIVO Stage independently on each display, or use the existing all-display group mode. Monitor-specific preferences, clock geometry, visualizer, brightness, and local backgrounds remain independent.
- Music, clock and rest display modes; muted local video, slideshow, and three local visual appearance profiles. Local image colors and smoother track transitions.
- Shared measured audio snapshots and bounded per-track media requests. Hidden or covered views suspend unnecessary rendering and polling; no fabricated beat. Background media playback and video support retained, subject to real Spotify testing.
- Preserve explicit manual update intent during an in-flight download, coalesce repeat clicks, retain signed verification and transactional installer. Keep the native Windows taskbar visible if the recovery guardian cannot start.
- Discord invite in About. Support consent and owner-only delivery paths tested in mocks; the live relay is not deployed. No bot credentials, private channel details or signing secrets included.

**Deutsch:** RIVO Stage pro Bildschirm einzeln öffnen und schließen oder alle Bildschirme gemeinsam verwenden. Eigene Hintergründe, Uhr, Visualizer, Ruhemodus und Designprofile je Bildschirm. Gemeinsame gemessene Audiodaten, weniger Arbeit für verdeckte Ansichten, verbesserte Update-Anforderung und Taskleisten-Fallback. Discord-Support bleibt bis zur Live-Prüfung deaktiviert.

See the [changelog](CHANGELOG.md) for previous releases.

## Automatic updates

The public build pins this repository and its dedicated Minisign public key. Automatic updates are enabled by default on clean installation, checked at startup and every 5 minutes, and installed when the desktop has been idle for 2 minutes and the app considers it safe. No GitHub token is required for public updates. The private Insider channel remains separate; an existing private channel configuration continues taking precedence. The Stable settings display that no token is required. If a previous Insider configuration is active, 1.0.7 explains that it overrides Stable and provides a help link. A migrated Stable profile no longer runs or repairs the obsolete private sync task. Existing private trust is intentionally not silently overwritten.

**Previous private beta testers:** installing the public beta over an existing Insider profile can preserve the local `update-channel.json` override. To opt in to anonymous public Stable updates, use the [tested one-time channel-switch helper](https://github.com/noelpascalgross-spec/rivo-dock-downloads/raw/main/tools/RIVO_1.0.6_Stable_Reparatur.zip) for the official 1.0.6 installation. SHA-256: `b23dee6f270cc9ecb881fbedc4cc403e3dcee6e4e3f93cf9663513bda45216cc`. This is an optional repair script, not a signed application update; inspect it and do not ignore unexpected warnings. It backs up the old configuration, disables only the identified RIVO private sync task, and retains the existing binaries. No token, signing password or Windows restart is required. Restart only RIVO Dock. New public installations do not need this migration.

The signed manifest verifies the release version, channel, platform, installer name, size and SHA-256. GitHub Actions signs only the explicitly approved installer digest; no private signing key is published. Same-version replacement and downgrades are rejected.

## Recovery

If you want the normal Windows taskbar back, use **Ctrl + Alt + Shift + R** or the Restore/Quit action in RIVO Studio. RIVO Dock can be uninstalled through Windows Settings → Apps → Installed apps.

## Tests & known limitations

- QA4: Windows build, 845 regular Rust tests passed (409 app, 422 core, 14 renderer), zero failures; 62 originally ignored tests were excluded from the regular suite. Two live DWD and four read-only native Windows VM tests passed separately (56 other ignored tests remain unexecuted). 43 portable Rust tests, 4 display preference tests, 31 synthetic browser checks, 16 mocked support tests, 3 release-gate checks and 5 offline signature/release checks passed.
- Six installer smoke assertions passed, including the official 1.1.5-to-1.1.8 upgrade, profile retention, locked-file rollback, preserving an unrelated process, downgrade rejection, reinstall/hash and uninstall.
- Public Stable signing workflow [#10](https://github.com/noelpascalgross-spec/rivo-dock-downloads/actions/runs/52879117588) passed. Anonymous downloads independently verified the signed manifest at its [signing commit](https://github.com/noelpascalgross-spec/rivo-dock-downloads/commit/4f835783d960ac3550d8339ccd35fb38ebeef2a0), both Minisign signatures, the pinned unchanged public key, and both public installer downloads (17,054,515 bytes; identical SHA-256). The raw main-branch endpoint still served the older valid 1.1.7 manifest during initial verification; CDN propagation may take time.
- Real interactive Windows login/reboot, physical displays/hotplug/audio/GPU, Spotify playback/video/minimize, gaming focus, actual location permissions, live Discord channel/DM delivery and end-to-end update relaunch remain unverified. Synthetic tests are not physical performance benchmarks.
- Public Beta for Windows 11 x64; no Authenticode certificate, separate signed update manifest.

## License and credits

The original upstream application, [Lucent Obsidian](https://github.com/Ayoub-Yone/Lucent-Obsidian), is MIT licensed; copyright (c) 2026 Ayoub-Yone. RIVO modifications include branding, shell/activity behavior, settings, and the installer/update system. See [LICENSE](LICENSE) and [CREDITS.md](CREDITS.md); dependency notices are included in the installer.

This repository contains public download and update distribution only. The development source repository and Insider feed remain private. Brand names identify integrations, not endorsement.
