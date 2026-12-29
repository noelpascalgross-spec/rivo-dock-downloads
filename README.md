# RIVO Dock — Public Beta 1.1.5

RIVO Dock is a customizable Windows desktop dock written in Rust. It combines dark glass materials, a mouse-edge reveal, running app shortcuts, Windows media controls and the RIVO Studio settings.

> **Public beta for Windows 11 x64.** Not a finished production release. The interactive desktop, restart, Spotify and actual automatic-download/relaunch tests on a real desktop are still pending. Please use the beta with that in mind.

## Download

[Official GitHub Beta Release](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/tag/v1.1.5)


[Download RIVO Dock 1.1.5 (Windows x64, EXE)](https://github.com/noelpascalgross-spec/rivo-dock-downloads/releases/download/v1.1.5/RIVO_Dock_1.1.5_x64-setup.exe)

SHA-256: `1778f369a73f5fedbb8a5674770670a73b7405243089d2f8ca641f03157a8055`

Installation is per user; a clean interactive installation can start RIVO Dock with Windows taskbar replacement, mouse-edge auto-hide, and login autostart. Existing RIVO settings are preserved. Windows may show an unknown-publisher or SmartScreen warning because the installer has **no Authenticode certificate**; RIVO's update signature is a separate mechanism. Verify the source and checksum. Do not ignore unexpected warnings.

## 1.1.5 — Immersive

- Multi-display Stage/rest view with shared media state, per-display local image, silent video and slideshow options, and grouped exit.
- Optional visual idle mode, separate from the actual Windows lock; peak visualizers, night dimming and work/cinema profiles.
- Notification grouping, configurable activity duration and chime, open/dismiss actions, count-only activity and configurable Control Center.
- Readable Glass, system-monitoring and timer widgets, optional Stage weather and DWD district warnings (configured WarnCellID).
- Background media remains visible across dock focus settings; merged Windows media sessions. The duplicate dock microphone activity capsule is hidden by default; Windows privacy indicators are unchanged.
- Permission-based weather location, retry/status and manual city selection; no silent default city on denial.
- Settings, translations, stable token-field visibility and Control Panel search fallback corrected.
- Support ticket form with explicit consent for optional screenshots. Delivery is disabled until a support endpoint is configured; live Discord forwarding is not deployed.

**Deutsch:** Musik- und Ruhemodus auf mehreren Bildschirmen, Hintergrundmedien, Benachrichtigungen, Mikrofonanzeige optional, Wetterstandort mit Einwilligung, neue Widgets und Fehlerkorrekturen. Discord-Zustellung ist noch nicht eingerichtet.

## Automatic updates

The public build pins this repository and its dedicated Minisign public key. Automatic updates are enabled by default on clean installation, checked at startup and every 5 minutes, and installed when the desktop has been idle for 2 minutes and the app considers it safe. No GitHub token is required for public updates. The private Insider channel remains separate; an existing private channel configuration continues taking precedence. The Stable settings display that no token is required. If a previous Insider configuration is active, 1.0.7 explains that it overrides Stable and provides a help link. A migrated Stable profile no longer runs or repairs the obsolete private sync task. Existing private trust is intentionally not silently overwritten.

**Previous private beta testers:** installing the public beta over an existing Insider profile can preserve the local `update-channel.json` override. To opt in to anonymous public Stable updates, use the [tested one-time channel-switch helper](https://github.com/noelpascalgross-spec/rivo-dock-downloads/raw/main/tools/RIVO_1.0.6_Stable_Reparatur.zip) for the official 1.0.6 installation. SHA-256: `b23dee6f270cc9ecb881fbedc4cc403e3dcee6e4e3f93cf9663513bda45216cc`. This is an optional repair script, not a signed application update; inspect it and do not ignore unexpected warnings. It backs up the old configuration, disables only the identified RIVO private sync task, and retains the existing binaries. No token, signing password or Windows restart is required. Restart only RIVO Dock. New public installations do not need this migration.

The signed manifest verifies the release version, channel, platform, installer name, size and SHA-256. GitHub Actions signs only the explicitly approved installer digest; no private signing key is published. Same-version replacement and downgrades are rejected.

## Recovery

If you want the normal Windows taskbar back, use **Ctrl + Alt + Shift + R** or the Restore/Quit action in RIVO Studio. RIVO Dock can be uninstalled through Windows Settings → Apps → Installed apps.

## Tests & known limitations

- QA5: Windows build, 837 regular Rust tests passed, zero failures, 62 ignored; 36 portable Rust tests passed. Eight mocked support checks and three offline release checks passed. Two live DWD tests passed separately.
- Windows installer smoke passed: official 1.1.3-to-1.1.5 upgrade, profile retention, locked-file rollback, downgrade rejection, reinstall and uninstall. Synthetic Stage checks passed.
- Public Stable signing workflow passed. Anonymous downloads independently verified the signed manifest at its signing commit, both Minisign signatures, SHA-256 and both public installer downloads (17,017,617 bytes). The raw main-branch endpoint may temporarily serve an older cached manifest.
- Real interactive Windows login/reboot, physical displays/audio/GPU, Spotify playback/video/minimize, actual location permissions, live Discord delivery and end-to-end update relaunch remain unverified. Synthetic tests are not performance benchmarks.
- Public Beta for Windows 11 x64; no Authenticode certificate, separate signed update manifest.

## License and credits

The original upstream application, [Lucent Obsidian](https://github.com/Ayoub-Yone/Lucent-Obsidian), is MIT licensed; copyright (c) 2026 Ayoub-Yone. RIVO modifications include branding, shell/activity behavior, settings, and the installer/update system. See [LICENSE](LICENSE) and [CREDITS.md](CREDITS.md); dependency notices are included in the installer.

This repository contains public download and update distribution only. The development source repository and Insider feed remain private. Brand names identify integrations, not endorsement.
