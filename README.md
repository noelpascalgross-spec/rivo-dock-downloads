# RIVO Dock — Public Beta 1.0.8

RIVO Dock is a customizable Windows desktop dock written in Rust. It combines dark glass materials, a mouse-edge reveal, running app shortcuts, Windows media controls and the RIVO Studio settings.

> **Public beta for Windows 11 x64.** Not a finished production release. The interactive desktop, restart, Spotify and actual automatic-download/relaunch tests on a real desktop are still pending. Please use the beta with that in mind.

## Download

[Official GitHub Beta Release](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/tag/v1.0.8)


[Download RIVO Dock 1.0.8 (Windows x64, EXE)](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/download/v1.0.8/RIVO_Dock_1.0.8_x64-setup.exe)

SHA-256: `55c012d408c50e94e854e4dcb9a52a25a687955802218de4e9ca322adbb76f0a`

Installation is per user; a clean interactive installation can start RIVO Dock with Windows taskbar replacement, mouse-edge auto-hide, and login autostart. Existing RIVO settings are preserved. Windows may show an unknown-publisher or SmartScreen warning because the installer has **no Authenticode certificate**; RIVO's update signature is a separate mechanism. Verify the source and checksum. Do not ignore unexpected warnings.

## Fluid Experience / Neuerungen

- Control Center: audio devices and volume, measured CPU/GPU/RAM, Windows Wi-Fi and Bluetooth settings, focus toggle; complete existing audio mixer in the Audio tab.
- RIVO Pulse: real recent audio peak levels over album artwork during playback with sound-wave animations enabled; output meter fallback if there is no matched player session.
- Search: up to eight recent apps launched from Search and Start favourites, locally stored.
- Clearer German and English update states and in-app changelog.

**Deutsch:** Neues Control Center mit Audio, CPU/GPU/RAM und WLAN-/Bluetooth-Schnellzugriff; Pulse-Pegelverlauf bei aktiver Wiedergabe; Suche mit zuletzt darüber gestarteten Apps und Favoriten; klarer Download-/Installationsstatus. Bestehende Einstellungen bleiben erhalten.

## Automatic updates

The public build pins this repository and its dedicated Minisign public key. Automatic updates are enabled by default on clean installation, checked at startup and every 5 minutes, and installed when the desktop has been idle for 2 minutes and the app considers it safe. No GitHub token is required for public updates. The private Insider channel remains separate; an existing private channel configuration continues taking precedence. The Stable settings display that no token is required. If a previous Insider configuration is active, 1.0.7 explains that it overrides Stable and provides a help link. A migrated Stable profile no longer runs or repairs the obsolete private sync task. Existing private trust is intentionally not silently overwritten.

**Previous private beta testers:** installing the public beta over an existing Insider profile can preserve the local `update-channel.json` override. To opt in to anonymous public Stable updates, use the [tested one-time channel-switch helper](https://github.com/noelpascalgross-spec/rivo-dock-downloads/raw/main/tools/RIVO_1.0.6_Stable_Reparatur.zip) for the official 1.0.6 installation. SHA-256: `b23dee6f270cc9ecb881fbedc4cc403e3dcee6e4e3f93cf9663513bda45216cc`. This is an optional repair script, not a signed application update; inspect it and do not ignore unexpected warnings. It backs up the old configuration, disables only the identified RIVO private sync task, and retains the existing binaries. No token, signing password or Windows restart is required. Restart only RIVO Dock. New public installations do not need this migration.

The signed manifest verifies the release version, channel, platform, installer name, size and SHA-256. GitHub Actions signs only the explicitly approved installer digest; no private signing key is published. Same-version replacement and downgrades are rejected.

## Recovery

If you want the normal Windows taskbar back, use **Ctrl + Alt + Shift + R** or the Restore/Quit action in RIVO Studio. RIVO Dock can be uninstalled through Windows Settings → Apps → Installed apps.

## Tests & known limitations

- Windows CI: archived source verified, 50 passing Rust tests (23 portable, 27 targeted native), Windows compilation, original RIVO icon; actual official 1.0.7-to-1.0.8 unattended installer upgrade, profile test-marker preservation, downgrade refusal, reinstall and uninstall checks.
- 1.0.8 release runner verified the dedicated public signing key and approved installer digest.
- Independent anonymous production Stable endpoint test: actual 1.0.8 manifest and installer downloaded without a token; signature, size and SHA-256 verified.
- Historical compiled Windows 1.0.7: stale private sync is blocked on Stable, while explicitly configured Insider sync remains available.
- Interactive dock animation, restart/autostart, media controls, RGB and a real update from one released version to another still need testing on Windows 11 PCs.
- Correct public/Insider identity, explanatory override hint, and current changelog.
- Isolated Windows 1.0.6 migration test: invalid/non-Stable binary rejected, verified installed version unchanged, original configuration backup and disabled private task, repeatable migration; interactive relaunch still pending.
- Optional provider integrations use original neutral labels/monograms, while locally installed app icons remain available.

## License and credits

The original upstream application, [Lucent Obsidian](https://github.com/Ayoub-Yone/Lucent-Obsidian), is MIT licensed; copyright (c) 2026 Ayoub-Yone. RIVO modifications include branding, shell/activity behavior, settings, and the installer/update system. See [LICENSE](LICENSE) and [CREDITS.md](CREDITS.md); dependency notices are included in the installer.

This repository contains public download and update distribution only. The development source repository and Insider feed remain private. Brand names identify integrations, not endorsement.
