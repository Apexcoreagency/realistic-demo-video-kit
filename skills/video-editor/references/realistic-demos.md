# Realistic demonstrations: the full method

## 1. What to show

For each spoken point, ask: *what would this look like in real life?* Then show that:

| Layer | Use it for | Source |
|---|---|---|
| **Stock footage** (full screen, 1–3 s) | People and situations: "when I started", "I love research", "clients will test you", "join communities" (someone texting) | Pexels (section 2) |
| **App screens** in a device mockup | Anything that happens in an app: tutorials, editors, errors, search, communities, chats, DMs, notifications | `templates/screens.js` (section 4) |
| **Your own screenshots** | Proof: your profile, comments, messages, results | You; blur other people unless they agreed |

What works:
- **Every list gets a visual per item.** "Reddit, Discord, X, Instagram" means the phone switches app on each word.
- **A video inside a screen really plays.** Extract frames from a stock clip and swap them by frame index (section 4.3).
- **Show the problem happening.** "The tutorial doesn't match anymore" becomes: tutorial plays → "a few months later" → cursor searches the step in the editor → "No results found" → "Run once" → error dialog.
- **Show the answer happening.** "Communities have answers" becomes a thread where a reply arrives, upvotes count up and a "✅ Solved" tag appears.
- **Demonstrate the call to action**: "DM me" becomes a DM being typed and sent.

## 2. Pexels: finding and downloading clips

Licence (pexels.com/license): free to use, including in ads, no credit required, editing allowed. Don't sell unedited copies, don't redistribute clips as stock, and don't suggest that a recognisable person endorses a product. Check the current licence page before commercial use.

**With an API key**, search `GET https://api.pexels.com/videos/search?query=…&orientation=portrait` (key in the `Authorization` header). Keep the key out of your code and chat logs.

**Without an API key** (new keys may be paused):
1. **Search** the web restricted to pexels.com, with queries like `pexels video man typing laptop night`. Collect the numeric IDs from result URLs (`pexels.com/video/…-1234567/`). The Pexels site blocks automated page fetches; don't try to get around that.
2. **Download** with `python scripts/pexels_get.py <id> <out_dir>`. It tries the CDN file names `https://videos.pexels.com/video-files/{id}/{id}-{quality}_{fps}fps.mp4` with a 1-byte range request and downloads the first that exists, preferring 1080×1920 portrait. Some IDs use other names and print `NONE`: pick another clip.
3. **Look before you use**: `scripts/pexels_sheet.py <clips_dir> <out_dir>` makes contact sheets (3 frames per clip with ID, size, length). Check the 9:16 crop actually contains the subject.
4. **Over-download**: 2–3 candidates per beat.

Search pattern: *person + action + setting + mood*, e.g. "woman texting phone night", "team meeting nodding", "hands typing close up", "whiteboard planning". Pick people who look like your audience.

## 3. B-roll base layer

`scripts/broll_base.py <aroll> <segments.json> <clips_dir> <base.mp4>`, where `segments.json` is `[[start, end, "pexels_id", source_in_seconds, x_centre], …]`:
- crops each clip to 9:16 around `x_centre` (0–1 across a landscape source), scales to 1080×1920;
- adds a slow push-in (100→106 %), light sharpening and a gentle grade so stock sits with your footage;
- overlays the clips on the talking head at their times; the voice stays continuous.

Clips run 1–3 s; use 2–4 quick clips in a row for lists. Text over a bright clip needs a dark gradient scrim.

## 4. Device mockups and app screens

Everything is HTML, rendered frame by frame into transparent PNGs and composited over `base.mp4`.

**Files**: `templates/overlay_template.html` (brand colours, caption box, animation helpers, render loop), `templates/screens.js` (devices and screens), your `scenes.js` (what appears when; start from `templates/scenes_starter.js`), `captions.json` (`[{"s": start, "e": end, "t": "text"}]`). Put `fonts/` (`python scripts/get_fonts.py <dir>`) and `demo/` (images the screens use) next to the HTML.

**Brand**: change `--accent`, `--highlight`, `--bg`, `--bg-deep`, `--caption-bg` and `--caption-text` at the top of the template.

### 4.1 Devices
- `laptop(t, at, screen, camKeys)`: laptop with `browser(tabs, activeTab, url, content)` inside (tabs, address bar).
- `phone(t, at, screen, {dark})`: phone with notch and status bar; screen content is scaled 1.28× so it reads on a phone.
- `deskBg()`: blurred desk photo (`demo/desk_bg.jpg`) with a soft glow; falls back to a dark gradient.

### 4.2 Camera moves
`camKeys` = `[[time, zoom, x, y], …]`, eased. Push in to 1.35–1.45× on what matters (the search box, the error, the result), hold, pull back before the next step. Don't zoom on cluttered moments.

### 4.3 A video playing inside a screen
`ffmpeg -ss 2 -i clip.mp4 -t 4.2 -vf "fps=30,scale=880:-2" demo/yt/%04d.jpg`, then pass the frame number to `ytPage(t, frame, progress, paused)`. The renderer waits for every image to decode before each screenshot, so frames don't flicker.

### 4.4 Interaction helpers
`cursor(t, keys, clicks)` (eased path, click ring), `typed(t, at, text, charsPerSecond)` (typing with caret), `pop(t, at)` (element pops in), `macNotif(t, at, colour, icon, app, message)` (desktop notification).

### 4.5 Screen catalogue
Every timed screen takes `(t, a)`, where `a` is when its action starts:

| Screen | What happens (seconds after `a`) |
|---|---|
| `lockScreen(t, a)` | Six app update notifications stack up, one every 0.33 s |
| `ytPage(t, frame, progress, paused, dim)` | YouTube watch page with your clip playing |
| `zapEditor(t, a)` | Zapier-style editor: steps appear, the search is typed (0.8), "No results found" (1.4) |
| `makeEditor(t, a)` | Make-style scenario: modules appear, "Run once" (1.3), modules tick, error dialog (2.36) |
| `googlePage(t, a)` | Search typed, results appear (1.55) |
| `flowCanvas(t, a)` | Workflow nodes and lines draw in, with an EXAMPLE badge |
| `redditFeed(t, a)` | Community feed that scrolls |
| `discordScr(t, a)` | Help channel: question, answer (0.4), thanks (0.85) |
| `xScr(t, a)` / `igScr(t, a)` | A post appears (Instagram uses `demo/ig2.jpg`) |
| `redditThread(t, a)` | Reply arrives, upvotes count to 87, "✅ Solved" and thanks (2.8) |
| `waScr(t, a)` | WhatsApp client chat labelled EXAMPLE CHAT, reply at 1.4 |
| `dmScr(t, a, {name, handle, avatar, msg})` | A viewer's DM is typed and sent (1.75) |

Edit the text inside a screen to fit your topic. Before building a new app screen, look at recent screenshots of the real app so colours and layout match what viewers see today.

## 5. Sound
Quiet effects that follow the action (about −20 to −27 dB under the voice): a whoosh about 0.7 s before each cut into a demo, a tick per click or checklist item, a soft pop per message or app switch, a ping only when a message arrives, a soft error on an error dialog. `scripts/sfx_place.py` places cue lists from your own licensed sound files; `scripts/mix_master.py` cleans the voice, ducks the music under it and masters to −14 LUFS with a true-peak limiter (≤ −1 dBTP). Use only music and effects you have a licence for, and note each source.

## 6. QC checklist
- [ ] Every point that can be shown is shown (lists get one visual per item).
- [ ] UI text inside devices is readable on a phone (zoom in if not).
- [ ] Videos inside screens actually play.
- [ ] Stock crops show the subject; text over bright clips has a scrim.
- [ ] Captions and key graphics stay out of the platform's UI zones (roughly the top 15 % and bottom 35 % of a 9:16 frame, and the right-side buttons).
- [ ] Invented workflows and chats carry "EXAMPLE"; no fake proof; other people blurred.
- [ ] Loudness about −14 LUFS, true peak ≤ −1 dBTP.
- [ ] Notes list every Pexels ID, the music and SFX sources, and that demo screens are illustrations.

## 7. Defaults
1080×1920, 30 fps. Captions: white rounded boxes, black Inter SemiBold about 50 px, centred at y ≈ 1490, 2–5 words. Highlight colour only for the one or two biggest words.
