# AI_HANDOFF — KarıncaTube — Turkish retro TV (separate app from Holte Station)

This file lets any developer or AI assistant (Claude, ChatGPT, Gemini, …) continue the project without earlier chat history. Keep it short and update it with every significant change.

## What it is
Retro TV that plays endless channels (YouTube sources, live streams, archives) in an old-TV interface for web, iPad and Android TV. GitHub Pages: https://fenerhotspur.github.io/karincatube/

## Entry points
- `index.html` — the whole web app (single file); `yt.html` — YouTube player page
- `*.json` — channel and cache data (`yt-sources.json`, `yt-cache.json`, `bake-web.json`, `tidsmaskine.json`, `update-log.json`)
- `tools/update.py` + `.github/workflows/opdater.yml` — scheduled data refresh
- `download/` — Android TV APKs; `hls.min.js` — HLS player (MIT)

## Latest change (v2.1.0, 2026-12-23)
- All v2.1.0 code is one block at the end of `index.html`, starting at the comment `v2.1.0`: on-TV search and connection test (`sg9`, `nt9` modals), offline notice (`net9`), translation cache.
- Performance rule: never measure layout inside `renderMenu` on every key press. Cache the result and re-measure only when style, size or row count changes.
- The Android app is a WebView shell around the same `index.html`. The APK was decoded from v2.0.0, patched and rebuilt with apktool; the signing key is not in this repo.
- Status: browser-tested; not yet tested on a real TV.

## Build / test
No build step: open `index.html` or the Pages URL. Data refresh: `python tools/update.py`. Android TV: install the APK from `download/` with adb. Test on the real TV (Chromecast with Google TV is the primary device, Thomson TV secondary).

## Known limitations
- Renaming this repository would break the Pages URL and the in-app update links — keep the name.
- Large single-file app: make small, verified edits.

## Rules
- The owner (GitHub: FenerHotspur) makes product decisions. Ask before purchases, publishing, deleting or visibility changes.
- Never commit secrets (keystores, API keys, Plex tokens, `.env`, `local.properties`).
- Work on a branch and open a pull request; never force-push the default branch.
- Keep this project separate from the owner's other projects (RetroVision, Holte Station, KarıncaTube, AntTube One, Teddy Vera).
