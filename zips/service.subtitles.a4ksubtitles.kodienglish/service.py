# -*- coding: utf-8 -*-
"""Kodi English: silently fetch an English subtitle when a video has none.

Kodi never searches on its own. This service waits for a video to start, looks at
the subtitle tracks already available (embedded or external) and, when none is
English, searches OpenSubtitles (BSPlayer as fallback), downloads the best match
and switches it on. Nothing is shown on screen.
"""

import threading
import traceback

import xbmc
import xbmcaddon

ADDON = xbmcaddon.Addon()
ENGLISH_CODES = ('eng', 'en', 'english')
START_DELAY_SECONDS = 4
# Trailers and clips: YouTube plays (resolved through its local proxy) and
# anything shorter than this are skipped; they have no IMDb id to search with.
MIN_DURATION_SECONDS = 300
YOUTUBE_MARKERS = ('plugin.video.youtube', 'youtube.com', 'googlevideo.com', 'dash?file=')


def log(message, level=xbmc.LOGINFO):
    xbmc.log('%s: auto-search - %s' % (ADDON.getAddonInfo('id'), message), level)


def has_english_subtitle(player):
    try:
        streams = player.getAvailableSubtitleStreams()
    except Exception:
        return False
    return any((str(code) or '').strip().lower() in ENGLISH_CODES for code in streams)


def skip_reason(player):
    paths = []
    try:
        paths.append(player.getPlayingFile())
    except Exception:
        pass
    for label in ('Player.FilenameAndPath', 'Player.Folderpath'):
        paths.append(xbmc.getInfoLabel(label))
    joined = ' '.join(str(path or '') for path in paths).lower()
    if any(marker in joined for marker in YOUTUBE_MARKERS):
        return 'YouTube video'
    try:
        total = player.getTotalTime()
    except Exception:
        total = 0
    if 0 < total < MIN_DURATION_SECONDS:
        return 'video shorter than %d minutes' % (MIN_DURATION_SECONDS // 60)
    return ''


class SubtitleWatcher(xbmc.Player):
    def __init__(self, monitor):
        xbmc.Player.__init__(self)
        self.monitor = monitor
        self.generation = 0

    def onPlayBackStopped(self):
        self.generation += 1

    def onPlayBackEnded(self):
        self.generation += 1

    def onAVStarted(self):
        self.generation += 1
        # Do the waiting and searching off Kodi's player callback thread.
        threading.Thread(target=self.auto_subtitle, args=(self.generation,), daemon=True).start()

    def auto_subtitle(self, generation):
        if not ADDON.getSettingBool('general.auto_search'):
            return
        if not self.isPlayingVideo():
            return
        if self.monitor.waitForAbort(START_DELAY_SECONDS):
            return
        if generation != self.generation or not self.isPlayingVideo():
            return
        reason = skip_reason(self)
        if reason:
            log('%s, not searching' % reason)
            return
        if has_english_subtitle(self):
            log('English subtitle already available, not searching')
            return
        log('no English subtitle found, searching silently')
        try:
            path = fetch_best_subtitle()
        except Exception as exc:
            log('search failed: %s\n%s' % (exc, traceback.format_exc()), xbmc.LOGWARNING)
            return
        if not path:
            log('no subtitle found')
            return
        if generation != self.generation or not self.isPlayingVideo():
            log('playback changed while searching, subtitle not applied')
            return
        self.setSubtitles(path)
        self.showSubtitles(True)
        log('applied subtitle %s' % path)


SDH_WORDS = ('sdh', 'hi', 'cc', 'hearing', 'impaired', 'en', 'eng', 'english')


def _name_key(name):
    words = ''.join(ch.lower() if ch.isalnum() else ' ' for ch in str(name or '')).split()
    return ' '.join(word for word in words if word not in SDH_WORDS)


def _is_sdh(result):
    if str(result.get('impaired', '')).lower() == 'true':
        return True
    return any(word in ('sdh', 'hi', 'cc') for word in ''.join(
        ch.lower() if ch.isalnum() else ' ' for ch in str(result.get('name', ''))).split())


def pick_best(results):
    """Top ranked result, unless it is SDH and an identical non-SDH one exists."""
    best = results[0]
    if not _is_sdh(best):
        return best
    key = _name_key(best.get('name'))
    for result in results[1:]:
        if not _is_sdh(result) and _name_key(result.get('name')) == key:
            return result
    return best


def fetch_best_subtitle():
    from a4kSubtitles import core

    # Another a4k call in the same interpreter could have switched this off.
    core.api_mode_enabled = True
    languages = core.kodi.get_kodi_setting('subtitles.languages') or 'English'
    if isinstance(languages, (list, tuple)):
        languages = ','.join(str(item) for item in languages if item)
    preferred = core.kodi.get_kodi_setting('locale.subtitlelanguage') or 'English'
    params = {'languages': str(languages) or 'English', 'preferredlanguage': str(preferred)}
    results = core.search(core, params)
    if not results:
        return ''
    best = pick_best(results)
    log('downloading %s from %s' % (best.get('name', ''), best.get('service_name', '')))
    return core.download(core, {'service_name': best['service_name'], 'action_args': best['action_args']})


def run():
    monitor = xbmc.Monitor()
    watcher = SubtitleWatcher(monitor)
    log('service started')
    while not monitor.abortRequested():
        if monitor.waitForAbort(5):
            break
    del watcher


if __name__ == '__main__':
    run()
