# RIVO Dock — Public Beta 1.1.7

RIVO Dock is a customizable Windows desktop dock written in Rust. It combines dark glass materials, a mouse-edge reveal, running app shortcuts, Windows media controls and the RIVO Studio settings.

> **Public beta for Windows 11 x64.** Not a finished production release. The interactive desktop, restart, Spotify and actual automatic-download/relaunch tests on a real desktop are still pending. Please use the beta with that in mind.

## Download

[Official GitHub Beta Release](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/tag/v1.1.7)


[Download RIVO Dock 1.1.7 (Windows x64, EXE)](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/download/v1.1.7/RIVO_Dock_1.1.7_x64-setup.exe)

SHA-256: `3bfd7da6a1da525a6740b6f98dd7d4d4dca0b8461cc3c4d42a7646f9f6893247`

Installation is per user; a clean interactive installation can start RIVO Dock with Windows taskbar replacement, mouse-edge auto-hide, and login autostart. Existing RIVO settings are preserved. Windows may show an unknown-publisher or SmartScreen warning because the installer has **no Authenticode certificate**; RIVO's update signature is a separate mechanism. Verify the source and checksum. Do not ignore unexpected warnings.

## 1.1.7 — Refinement

- Manual one-click update request even with a game/fullscreen active; verified download/retry, clearer progress and pre-update dock profile protection.
- Shared multi-display visualizer driven by measured system spectrum or player peak history; adjustable appearance, smoother background/glass effects and wider media tile.
- Adaptive load effects, process diagnostics and weather refresh improvements.
- Support relay supports independently tested Discord channel and DM delivery paths in mocks; live relay is not deployed. No bot credentials are bundled in the installer.
- Existing Stage modes and backgrounds remain available.

**Deutsch:** Ein-Klick-Update, synchronisierte Musikvisualisierung auf mehreren Bildschirmen, flüssigere Glas- und Hintergrundeffekte, Medienanzeige, Lastanpassung, Wetter und Diagnose. Discord-Zustellung ist noch nicht live.

See the [changelog](CHANGELOG.md) for previous releases.

## Automatic updates

The public build pins this repository and its dedicated Minisign public key. Automatic updates are enabled by default on clean installation, checked at startup and every 5 minutes, and installed when the desktop has been idle for 2 minutes and the app considers it safe. No GitHub token is required for public updates. The private Insider channel remains separate; an existing private channel configuration continues taking precedence. The Stable settings display that no token is required. If a previous Insider configuration is active, 1.0.7 explains that it overrides Stable and provides a help link. A migrated Stable profile no longer runs or repairs the obsolete private sync task. Existing private trust is intentionally not silently overwritten.

**Previous private beta testers:** installing the public beta over an existing Insider profile can preserve the local `update-channel.json` override. To opt in to anonymous public Stable updates, use the [tested one-time channel-switch helper](https://github.com/noelpascalgross-spec/rivo-dock-downloads/raw/main/tools/RIVO_1.0.6_Stable_Reparatur.zip) for the official 1.0.6 installation. SHA-256: `b23dee6f270cc9ecb881fbedc4cc403e3dcee6e4e3f93cf9663513bda45216cc`. This is an optional repair script, not a signed application update; inspect it and do not ignore unexpected warnings. It backs up the old configuration, disables only the identified RIVO private sync task, and retains the existing binaries. No token, signing password or Windows restart is required. Restart only RIVO Dock. New public installations do not need this migration.

The signed manifest verifies the release version, channel, platform, installer name, size and SHA-256. GitHub Actions signs only the explicitly approved installer digest; no private signing key is published. Same-version replacement and downgrades are rejected.

## Recovery

If you want the normal Windows taskbar back, use **Ctrl + Alt + Shift + R** or the Restore/Quit action in RIVO Studio. RIVO Dock can be uninstalled through Windows Settings → Apps → Installed apps.

## Tests & known limitations

- QA3: Windows build, 840 regular Windows Rust tests passed, zero failures, 62 ignored; 37 portable Rust tests passed. 16 mocked support tests and 3 offline release checks passed. Two live DWD tests passed separately.
- Windows installer smoke passed: official 1.1.5-to-1.1.7 upgrade, profile marker retention, locked-file rollback, downgrade rejection, reinstall and uninstall. Synthetic Stage checks passed.
- Public Stable signing workflow [#9](https://github.com/noelpascalgross-spec/rivo-dock-downloads/actions/runs/52663213238) passed. Anonymous downloads independently verified the manifest at its [signing commit](https://github.com/noelpascalgross-spec/rivo-dock-downloads/commit/88d2dfe0490e6c03300b4cf18a2ce5f6993d9eac), both Minisign signatures, SHA-256 and both public installer downloads (17,013,210 bytes). The raw main-branch endpoint was still serving an older cached manifest during verification; it may take a little time to update.
- Real interactive Windows login/reboot, physical displays/audio/GPU, Spotify playback/video/minimize, gaming focus, actual location permissions, live Discord channel/DM delivery and end-to-end update relaunch remain unverified. Synthetic tests are not performance benchmarks.
- Public Beta for Windows 11 x64; no Authenticode certificate, separate signed update manifest.

## License and credits

The original upstream application, [Lucent Obsidian](https://github.com/Ayoub-Yone/Lucent-Obsidian), is MIT licensed; copyright (c) 2026 Ayoub-Yone. RIVO modifications include branding, shell/activity behavior, settings, and the installer/update system. See [LICENSE](LICENSE) and [CREDITS.md](CREDITS.md); dependency notices are included in the installer.

This repository contains public download and update distribution only. The development source repository and Insider feed remain private. Brand names identify integrations, not endorsement.
