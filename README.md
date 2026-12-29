# RIVO Dock — Public Beta 1.1.3

RIVO Dock is a customizable Windows desktop dock written in Rust. It combines dark glass materials, a mouse-edge reveal, running app shortcuts, Windows media controls and the RIVO Studio settings.

> **Public beta for Windows 11 x64.** Not a finished production release. The interactive desktop, restart, Spotify and actual automatic-download/relaunch tests on a real desktop are still pending. Please use the beta with that in mind.

## Download

[Official GitHub Beta Release](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/tag/v1.1.3)


[Download RIVO Dock 1.1.3 (Windows x64, EXE)](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/download/v1.1.3/RIVO_Dock_1.1.3_x64-setup.exe)

SHA-256: `202111fed87831f1c30ab218fb7045a237aa5bec3ecdc7445b0e0718ea04a3e7`

Installation is per user; a clean interactive installation can start RIVO Dock with Windows taskbar replacement, mouse-edge auto-hide, and login autostart. Existing RIVO settings are preserved. Windows may show an unknown-publisher or SmartScreen warning because the installer has **no Authenticode certificate**; RIVO's update signature is a separate mechanism. Verify the source and checksum. Do not ignore unexpected warnings.

## 1.1.3 — Recovery Guard / Sync Experience

Includes all 1.1.2 changes.

- Dock weather tile and optional Windows location; manual city selection remains available.
- Shared measured system-audio FFT for all docks, independent of the Spotify window's monitor.
- Local Stage images, silent local videos and slideshows per screen; visual profiles and materials.
- Recovery Guard: bounded restart attempts after an unexpected exit (3/6/12 seconds), with restart-loop and intentional-stop protection.
- Existing media controls and Stage options remain; direct Spotify Canvas/video behavior on real hardware is not verified.

**Deutsch:** Wetter im Dock, optionale Standortabfrage, gemeinsamer Audiopegel auf allen Bildschirmen, lokale Musikmodus-Hintergründe und Neustartschutz.

## Automatic updates

The public build pins this repository and its dedicated Minisign public key. Automatic updates are enabled by default on clean installation, checked at startup and every 5 minutes, and installed when the desktop has been idle for 2 minutes and the app considers it safe. No GitHub token is required for public updates. The private Insider channel remains separate; an existing private channel configuration continues taking precedence. The Stable settings display that no token is required. If a previous Insider configuration is active, 1.0.7 explains that it overrides Stable and provides a help link. A migrated Stable profile no longer runs or repairs the obsolete private sync task. Existing private trust is intentionally not silently overwritten.

**Previous private beta testers:** installing the public beta over an existing Insider profile can preserve the local `update-channel.json` override. To opt in to anonymous public Stable updates, use the [tested one-time channel-switch helper](https://github.com/noelpascalgross-spec/rivo-dock-downloads/raw/main/tools/RIVO_1.0.6_Stable_Reparatur.zip) for the official 1.0.6 installation. SHA-256: `b23dee6f270cc9ecb881fbedc4cc403e3dcee6e4e3f93cf9663513bda45216cc`. This is an optional repair script, not a signed application update; inspect it and do not ignore unexpected warnings. It backs up the old configuration, disables only the identified RIVO private sync task, and retains the existing binaries. No token, signing password or Windows restart is required. Restart only RIVO Dock. New public installations do not need this migration.

The signed manifest verifies the release version, channel, platform, installer name, size and SHA-256. GitHub Actions signs only the explicitly approved installer digest; no private signing key is published. Same-version replacement and downgrades are rejected.

## Recovery

If you want the normal Windows taskbar back, use **Ctrl + Alt + Shift + R** or the Restore/Quit action in RIVO Studio. RIVO Dock can be uninstalled through Windows Settings → Apps → Installed apps.

## Tests & known limitations

- Windows CI: successful Windows build, 118 passing Rust tests, including native, audio-source and recovery policy/event tests; synthetic Stage browser checks passed.
- Windows installer smoke checks passed: official 1.1.1-to-1.1.3 upgrade, profile preservation, downgrade refusal, reinstall and uninstall.
- Public Stable signing workflow passed. Anonymous downloads of the manifest at its signing commit, the feed installer and the release installer independently verified both Minisign signatures, SHA-256 and size (16,852,027 bytes). The raw main-branch endpoint may temporarily serve an older cached manifest.
- Real interactive Windows login/reboot/crash recovery, Spotify playback/video, physical multi-monitor audio/GPU performance and actual automatic update relaunch on a user's desktop remain unverified. Synthetic tests are not performance benchmarks. This is a Public Beta.
- The installer has no Authenticode certificate; the signed update manifest is separate.

## License and credits

The original upstream application, [Lucent Obsidian](https://github.com/Ayoub-Yone/Lucent-Obsidian), is MIT licensed; copyright (c) 2026 Ayoub-Yone. RIVO modifications include branding, shell/activity behavior, settings, and the installer/update system. See [LICENSE](LICENSE) and [CREDITS.md](CREDITS.md); dependency notices are included in the installer.

This repository contains public download and update distribution only. The development source repository and Insider feed remain private. Brand names identify integrations, not endorsement.
