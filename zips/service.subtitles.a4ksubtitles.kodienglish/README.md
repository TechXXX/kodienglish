# a4kSubtitles English

Lean a4kSubtitles build for the Kodi English repository
(`service.subtitles.a4ksubtitles.kodienglish`).

It is a normal Kodi subtitle service: pick it as the default TV show / movie
subtitle service (Settings > Player > Language) and use the subtitle search in
the player. It downloads subtitles in the languages set in Kodi, which is
English for Kodi English.

Sources: OpenSubtitles is searched first (it needs a free account; enter the
login under Settings > Accounts). BSPlayer is only searched as a fallback when
OpenSubtitles returns nothing. The other services were removed.

Compared with the DutchTech build, this one has no background playback
service, no AI translation, no automatic subtitle selection or timing sync, and
no hooks for Fen Light. It is based on newt-sc/a4kSubtitles (MIT).
