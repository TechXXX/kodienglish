# Kodi English Setup Kit

Setup helper for the Kodi English repository (`repository.kodienglish`).

This package contains no credentials. Secrets (TorBox key, Gemini keys and the
Kodi webserver login) are fetched from a private bridge after you enter the
setup password.

Everything bundled here is English: the presets target Fen Light English
(`plugin.video.fenlight.kodienglish`), the Kodi English Fuse 3 and Arctic
Horizon 2 English skins, and the English CocoScrapers setup. Nothing in this
add-on is shared with, or depends on, the Dutch repository.

## What It Does

- Kodi sources for the English repository, CocoScrapers, Fen Light and
  jurialmunkey (no personal network shares)
- Fen Light English settings preset (English TMDb, downloads under
  `plugin.video.fenlight.kodienglish`); existing Trakt and debrid logins are kept
- TorBox API key and AIOStreams manifest URL for Fen Light English
- OpenSubtitles login for a4kSubtitles English (from the private bridge, never stored in the package)
- Cocoscrapers undesirable filters
- Kodi `advancedsettings.xml` network settings and webserver credentials
- keymaps (including Quick Rescrape English) and default favourites, merged into
  the live profile without removing existing favourites
- English GUI settings preset and English skin settings presets (manual restore,
  not part of `Install everything`)
- maintenance utilities such as thumbnail cache cleanup and debug bundle export

## Install Everything Order

1. Kodi sources
2. Fen Light settings preset
3. TorBox API key and Manifest URL
4. OpenSubtitles login for a4kSubtitles
5. Cocoscrapers filters
6. Kodi network/webserver settings
7. Kodi keymaps
8. Default favourites

Fen Light Gemini AI Search keys and the KodiSkin Widget Importer are in
`Optional setup (not included)`. The individual steps are available as manual
re-runs in their own folder.

The order matters: Fen Light settings can wipe TorBox values if restored after
TorBox, so `Install everything` runs the safe order.

## Secrets

Secrets come from the private bridge, not this repository. Keep bundled presets
sanitized.
