# RIVO Dock — Public Beta 1.0.6

RIVO Dock is a customizable Windows desktop dock written in Rust. It combines dark glass materials, a mouse-edge reveal, running app shortcuts, Windows media controls and the RIVO Studio settings.

> **Public beta for Windows 11 x64.** Not a finished production release. The interactive desktop, restart, Spotify and actual automatic-download/relaunch tests on a real desktop are still pending. Please use the beta with that in mind.

## Download

[Official GitHub Beta Release](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/tag/v1.0.6)


[Download RIVO Dock 1.0.6 (Windows x64, EXE)](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/download/v1.0.6/RIVO_Dock_1.0.6_x64-setup.exe)

SHA-256: `ba436370d45f852c28a27ec81d88dc094b6a48afcfdb85a4cdecaebfc46c128e`

Installation is per user; a clean interactive installation can start RIVO Dock with Windows taskbar replacement, mouse-edge auto-hide, and login autostart. Existing RIVO settings are preserved. Windows may show an unknown-publisher or SmartScreen warning because the installer has **no Authenticode certificate**; RIVO's update signature is a separate mechanism. Verify the source and checksum. Do not ignore unexpected warnings.

## Automatic updates

The public build pins this repository and its dedicated Minisign public key. Automatic updates are enabled by default on clean installation, checked at startup and every 5 minutes, and installed when the desktop has been idle for 2 minutes and the app considers it safe. No GitHub token is required for public updates. The private Insider channel remains separate; an existing private channel configuration continues taking precedence. The Stable settings now display that no token is required; Insider settings remain available in the private channel.

**For previous private-beta users running official 1.0.6:** if Studio says Insider, the local private override is still active. [Download the one-time Stable migration helper](https://github.com/noelpascalgross-spec/rivo-dock-downloads/raw/main/tools/RIVO_1.0.6_Stable_Reparatur.zip). Extract and run `RIVO_STABLE_WECHSEL.cmd`. It backs up the old configuration, disables only the identified RIVO private synchronization task, and restarts the existing installed version without replacing binaries. No token, signing password or Windows restart. SHA-256: `b23dee6f270cc9ecb881fbedc4cc403e3dcee6e4e3f93cf9663513bda45216cc`. Tested using the official 1.0.6 installer on isolated Windows; interactive desktop relaunch still pending. New Stable installs do not need this helper. The helper is an optional script, not a signed application update; inspect it and do not ignore unexpected warnings.

The signed manifest verifies the release version, channel, platform, installer name, size and SHA-256. GitHub Actions signs only the explicitly approved installer digest; no private signing key is published. Same-version replacement and downgrades are rejected.

## Recovery

If you want the normal Windows taskbar back, use **Ctrl + Alt + Shift + R** or the Restore/Quit action in RIVO Studio. RIVO Dock can be uninstalled through Windows Settings → Apps → Installed apps.

## Tests & known limitations

- Windows CI: archived source verified, 20 passing Rust tests, Windows compilation, original RIVO icon; actual official 1.0.5-to-1.0.6 unattended installer upgrade, profile test-marker preservation, downgrade refusal, reinstall and uninstall checks.
- Dedicated public key signature self-test.
- Interactive dock animation, restart/autostart, media controls, RGB and a real update from one released version to another still need testing on Windows 11 PCs.
- The About screen and update settings now show the correct public-channel identity; the changelog follows the current version.
- Optional provider integrations use original neutral labels/monograms, while locally installed app icons remain available.

## License and credits

The original upstream application, [Lucent Obsidian](https://github.com/Ayoub-Yone/Lucent-Obsidian), is MIT licensed; copyright (c) 2026 Ayoub-Yone. RIVO modifications include branding, shell/activity behavior, settings, and the installer/update system. See [LICENSE](LICENSE) and [CREDITS.md](CREDITS.md); dependency notices are included in the installer.

This repository contains public download and update distribution only. The development source repository and Insider feed remain private. Brand names identify integrations, not endorsement.
