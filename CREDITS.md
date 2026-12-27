# Credits

## Orchard Core (concepts only)

Lucent's module vocabulary borrows ideas from [Orchard Core](https://github.com/OrchardCMS/OrchardCore),
the open-source .NET CMS by the .NET Foundation and contributors, licensed under the BSD 3-Clause License
([LICENSE.txt](https://github.com/OrchardCMS/OrchardCore/blob/main/LICENSE.txt)).

Ideas taken, re-implemented from scratch:

- **Modules you can switch on and off** (Orchard "features"): Settings › Modules hides a widget module from the
  dock and the picker without losing its place in the layout (`disabledModules`).
- **Recipes**: a JSON file that sets up a site in one step in Orchard; here a `.lucent-recipe.json` holds a dock
  layout and its look.
- **Declared capabilities per module** (Orchard module manifests): each widget lists what it reads or changes on
  the PC (`capabilities`), shown as badges in Settings › Modules.

No Orchard Core source code, assets or text are included in Lucent.

## Libraries

Dependencies keep their own licenses, listed in `Cargo.toml` and the crates' manifests (winit, wgpu, the `windows`
crate, rusqlite, reqwest and the others). `vendor/glyphon` is a patched copy of
[glyphon](https://github.com/grovesNL/glyphon) (MIT, Apache 2.0 or zlib). The Inter typeface is under the SIL Open Font
License (`crates/rivo-render/fonts/Inter-LICENSE.txt`). Glyphs come from [Lucide](https://lucide.dev) (ISC).
Provider tiles in the public beta use original neutral RIVO monograms. Native application icons are read from installed Windows applications, not bundled provider artwork. Brand names identify integrations, not endorsement.

## RIVO activity integrations
RIVO uses the Windows SMTC and microphone interfaces, Steam's local read-only
manifest fields, and the documented OBS WebSocket 5 protocol
(https://github.com/obsproject/obs-websocket/blob/master/docs/generated/protocol.md).
OBS status is opt-in and limited to localhost. New Rust components
(tungstenite and sha2) have their notices in THIRD_PARTY_NOTICES.txt.
The installer includes the upstream MIT license, these credits
and the generated dependency notices.

## RIVO branding
The original RIVO Dashboard app icon was reused from the project owner´s saved
Rivo-27.0-Login-Vorschau.html. It is embedded unchanged as PNG; the ICO is a
Windows-format conversion. See docs/BRANDING.md. Third-party brand rights and
RIVO artwork are distinct from the source-code license.
