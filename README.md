# Realistic Demo Video Kit

An AI agent skill that edits short vertical videos (TikTok, Reels, Shorts, ads) the way a pro short-form editor would, and **shows** each point instead of only saying it:

- **Full editing style**: tight cuts, word-timed captions, a strong hook, chapter tags, word swaps, kinetic text, one clear call to action
- **Realistic demonstrations**: free Pexels stock footage as B-roll, plus real-looking app screens in phone and laptop mockups (YouTube with a clip actually playing, Zapier, Make, Google, Reddit, Discord, X, Instagram, WhatsApp, DMs, notifications) with cursor clicks, typing and camera push-ins
- **Sound and finish**: effects that follow the action, ducked music, a −14 LUFS master, safe-zone and honesty checks
- **Your brand**: one brand file with your name, colours, fonts, logo, voice and CTA; every edit follows it
- **Extras**: cover-image prompts and post descriptions

It works with **Gemini CLI** and **Claude Code** (any agent that reads `SKILL.md` skills).

![Preview of the showcase video](docs/preview.jpg)

---

## Set it up (Gemini CLI, about 20 minutes)

You need a laptop or desktop (Windows, Mac or Linux). The skill runs real video tools on your computer.

### 1. Install the tools
- **Node.js 20 or newer**: from nodejs.org
- **Gemini CLI**: `npm install -g @google/gemini-cli`
- **ffmpeg**: from ffmpeg.org (Mac: `brew install ffmpeg`, Windows: `winget install ffmpeg`)
- **Python 3** with two packages: `pip install pillow numpy`
- **Playwright** (renders the app screens): `npm install -g playwright` then `npx playwright install chromium`
- **Git**: from git-scm.com
- **Emoji font** (Linux only): `sudo apt install fonts-noto-color-emoji`

Run `gemini` once and sign in with your Google account. If you prefer an API key from Google AI Studio, set it as the `GEMINI_API_KEY` environment variable on your own computer. Never paste the key into a chat or a file in this repo.

### 2. Fork this repo
Click **Fork** at the top of this page. You now have your own copy at `github.com/<your-username>/realistic-demo-video-kit`.

### 3. Download your fork and connect the skill
```bash
git clone https://github.com/<your-username>/realistic-demo-video-kit.git
gemini skills link realistic-demo-video-kit/skills/video-editor --consent
gemini skills list
```
`gemini skills list` should show **video-editor [Enabled]**. `link` uses your downloaded copy directly, so updates and your brand file stay in one place.

### 4. Add your brand
Open `realistic-demo-video-kit/skills/video-editor/brand/brand.md` and fill it in. The quick way: paste the whole file into the AI chat that already knows your business (for example Google AI Studio) and say *"Fill this in for my business. Keep the same headings."* Paste the answer back into the file.

Your fork is public, so don't put anything private in the brand file (phone numbers, prices, client names). Then save it to your fork:
```bash
cd realistic-demo-video-kit
git add skills/video-editor/brand/brand.md
git commit -m "Add my brand"
git push
```

### 5. Edit a video
Put your raw clips in a folder, open a terminal there, run `gemini` (say yes when it asks to trust the folder) and ask, for example:

> Use the video-editor skill to edit `clip1.mp4` and `clip2.mp4` into a 60-second TikTok. Show each point with realistic demos.

It plans the edit, finds Pexels footage, builds the screens, renders, and gives you the MP4 with notes. Review it before you post: the skill never posts anything.

Want to see what it can do first? Run:
```bash
bash realistic-demo-video-kit/skills/video-editor/examples/showcase/build.sh
```
It downloads two free Pexels clips and renders a 32-second showcase to `skills/video-editor/examples/showcase/build/showcase.mp4`.

---

## Getting updates

The skill keeps improving in the original repo. To get the improvements:
1. On **your fork's** GitHub page, click **Sync fork**, then **Update branch**.
2. On your computer:
   ```bash
   cd realistic-demo-video-kit
   git pull
   ```
That's it: `link` means Gemini CLI uses the new version straight away. Your `brand.md` is yours: the original repo never changes it after the first version, so syncing never overwrites your brand.

---

## Using Claude Code instead
```bash
git clone https://github.com/<your-username>/realistic-demo-video-kit.git
mkdir -p ~/.claude/skills
ln -s "$PWD/realistic-demo-video-kit/skills/video-editor" ~/.claude/skills/video-editor
```
Then ask Claude to edit your video with the video-editor skill. Updates work the same way (Sync fork, then `git pull`).

---

## What's inside `skills/video-editor/`

| Path | Purpose |
|---|---|
| `SKILL.md` | The editing method: modes, house style, realistic demos, cutting, captions, motion, sound, QC, cover and description |
| `brand/brand.md` | Your brand settings (you fill this in) |
| `references/realistic-demos.md` | Pexels search and download, B-roll, device mockups, camera moves, screen catalogue, sound, QC |
| `scripts/` | Tested tools: Pexels download (no API key), contact sheets, B-roll base, frame renderer, sound effects, mix and master, fonts |
| `templates/` | Overlay page (brand colours at the top), device and app-screen library, starter scenes |
| `examples/showcase/` | The 32-second demo: scenes, captions and one-command build |

## Use it responsibly
- Demo screens are **illustrations**: names, handles and posts in them are made up. Label invented workflows and client chats "EXAMPLE", and never present a built screen as proof of results, clients or income.
- App names and logos belong to their owners; the screens only suggest each app's look.
- Stock clips follow the [Pexels licence](https://www.pexels.com/license/): free for commercial use and ads, no credit required. Don't suggest people in clips endorse anything, and don't redistribute clips as stock. Clips are downloaded when you build, not stored in this repo.
- Use only music and sound effects you have a licence for.
- Blur other people's names and photos unless they agreed.

## Licence
Code, templates and docs: MIT (see `LICENSE`).

Made by ApexCore Builds.
