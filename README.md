# RIVO Dock — Public Beta 1.1.1

RIVO Dock is a customizable Windows desktop dock written in Rust. It combines dark glass materials, a mouse-edge reveal, running app shortcuts, Windows media controls and the RIVO Studio settings.

> **Public beta for Windows 11 x64.** Not a finished production release. The interactive desktop, restart, Spotify and actual automatic-download/relaunch tests on a real desktop are still pending. Please use the beta with that in mind.

## Download

[Official GitHub Beta Release](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/tag/v1.1.1)


[Download RIVO Dock 1.1.1 (Windows x64, EXE)](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/download/v1.1.1/RIVO_Dock_1.1.1_x64-setup.exe)

SHA-256: `74b34d144d6ba108ddb81b5f7581f5603dda4c7317bde465bbe98847e0f2dc79`

Installation is per user; a clean interactive installation can start RIVO Dock with Windows taskbar replacement, mouse-edge auto-hide, and login autostart. Existing RIVO settings are preserved. Windows may show an unknown-publisher or SmartScreen warning because the installer has **no Authenticode certificate**; RIVO's update signature is a separate mechanism. Verify the source and checksum. Do not ignore unexpected warnings.

## 1.1.1 — Stage customization

- Keep the existing Spotify video mode as the default Stage background; optionally import a local image instead.
- Cinema, image fit, clock and history controls; saved preferences and switching back to video mode.
- Audio activity indication uses measured peaks where available rather than invented samples.
- Existing dock, control center and media controls remain available.

**Deutsch:** Eigene Bilder im Musikmodus, einstellbare Bilddarstellung, Uhr und Verlauf; der bestehende Spotify-Videomodus bleibt erhalten. Einstellungen werden gespeichert.

## Automatic updates

The public build pins this repository and its dedicated Minisign public key. Automatic updates are enabled by default on clean installation, checked at startup and every 5 minutes, and installed when the desktop has been idle for 2 minutes and the app considers it safe. No GitHub token is required for public updates. The private Insider channel remains separate; an existing private channel configuration continues taking precedence. The Stable settings display that no token is required. If a previous Insider configuration is active, 1.0.7 explains that it overrides Stable and provides a help link. A migrated Stable profile no longer runs or repairs the obsolete private sync task. Existing private trust is intentionally not silently overwritten.

**Previous private beta testers:** installing the public beta over an existing Insider profile can preserve the local `update-channel.json` override. To opt in to anonymous public Stable updates, use the [tested one-time channel-switch helper](https://github.com/noelpascalgross-spec/rivo-dock-downloads/raw/main/tools/RIVO_1.0.6_Stable_Reparatur.zip) for the official 1.0.6 installation. SHA-256: `b23dee6f270cc9ecb881fbedc4cc403e3dcee6e4e3f93cf9663513bda45216cc`. This is an optional repair script, not a signed application update; inspect it and do not ignore unexpected warnings. It backs up the old configuration, disables only the identified RIVO private sync task, and retains the existing binaries. No token, signing password or Windows restart is required. Restart only RIVO Dock. New public installations do not need this migration.

The signed manifest verifies the release version, channel, platform, installer name, size and SHA-256. GitHub Actions signs only the explicitly approved installer digest; no private signing key is published. Same-version replacement and downgrades are rejected.

## Recovery

If you want the normal Windows taskbar back, use **Ctrl + Alt + Shift + R** or the Restore/Quit action in RIVO Studio. RIVO Dock can be uninstalled through Windows Settings → Apps → Installed apps.

## Tests & known limitations

- Windows CI: successful Windows build, 91 passing Rust tests (26 portable, 63 targeted native, 2 audio-source tests).
- Eight synthetic Stage browser checks passed: video-mode defaults, local-image import/rendering, cinema/history/image-fit/clock controls, responsiveness smoke check, simulated audio peak/source handling, persistence and video switching, invalid image/removal, Escape and repeated hide/resume.
- Windows installer smoke checks passed: official 1.0.8-to-1.1.1 upgrade, profile preservation, downgrade refusal, reinstall hash and uninstall.
- The existing public Stable signing workflow passed. Independent anonymous downloads of the signed manifest at its signing commit, the feed installer and the release installer verified both Minisign signatures, SHA-256 and size (16,730,183 bytes). The raw main-branch endpoint may briefly serve an older cached manifest.
- Real interactive Windows login/restart, Spotify playback/video, physical GPU/audio performance and actual automatic download/relaunch on a user's desktop remain unverified. Synthetic tests are not performance benchmarks. This is a Public Beta.
- The installer has no Authenticode certificate; the signed update manifest is separate.

## License and credits

The original upstream application, [Lucent Obsidian](https://github.com/Ayoub-Yone/Lucent-Obsidian), is MIT licensed; copyright (c) 2026 Ayoub-Yone. RIVO modifications include branding, shell/activity behavior, settings, and the installer/update system. See [LICENSE](LICENSE) and [CREDITS.md](CREDITS.md); dependency notices are included in the installer.

This repository contains public download and update distribution only. The development source repository and Insider feed remain private. Brand names identify integrations, not endorsement.
