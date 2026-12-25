# Set up the video editor on a Windows laptop

A step-by-step guide. No coding experience needed. It takes about **45 minutes the first time**. After that, editing a video is just: open a window, type what you want.

**What you need**
- A Windows 10 or 11 laptop with about **10 GB of free space**
- Internet (the first setup downloads about 1–2 GB)
- A **Google account** (for Gemini, the AI that does the editing)
- A **GitHub account** (free, at github.com: this is where the skill lives)

**How to read this guide**
- A grey box like `this` is a **command**. You copy it, paste it into the blue PowerShell window, and press **Enter**.
- To paste in PowerShell: **right-click** inside the window (or press Ctrl + V).
- Do the parts in order. Each part ends with a **✅ Check** so you know it worked.

---

## Part 1. Open PowerShell (the command window)

1. Click the **Start** button (Windows logo, bottom left).
2. Type **PowerShell**.
3. Click **Windows PowerShell**. A blue or black window opens with a blinking cursor. This is where you paste commands.

Keep this window open. In some steps you'll be told to **close it and open it again**: that's how Windows notices newly installed tools.

---

## Part 2. Install the tools (one time only)

You're installing five free programs:

| Tool | What it does |
|---|---|
| Node.js | Runs Gemini and the screen-drawing tool |
| Git | Downloads the skill from GitHub and keeps it updated |
| Python | Runs the video scripts |
| FFmpeg | Cuts, joins and exports the video |
| Gemini CLI | The AI editor itself |

### 2.1 Node.js, Git and FFmpeg
Paste these **one at a time**, pressing Enter after each. If it asks you to agree to terms, type **Y** and press Enter. If Windows pops up *"Do you want to allow this app to make changes?"*, click **Yes**.

```
winget install -e --id OpenJS.NodeJS.LTS
```
```
winget install -e --id Git.Git
```
```
winget install -e --id Gyan.FFmpeg
```

> If it says `winget is not recognized`, open the **Microsoft Store**, search **App Installer**, click **Update** (or **Get**), then try again.

### 2.2 Python
1. Go to **python.org/downloads** and click the big yellow **Download Python** button.
2. Open the file you downloaded.
3. ⚠️ **Important:** at the bottom of the first screen, **tick the box "Add python.exe to PATH"**.
4. Click **Install Now**, wait, then click **Close**.

### 2.3 Close and reopen PowerShell
Close the PowerShell window and open a new one (Part 1 again).

**✅ Check:** paste these one at a time. Each should print a version number, not an error.
```
node -v
```
```
git --version
```
```
python --version
```
```
ffmpeg -version
```

> `python` opens the Microsoft Store instead? You missed the "Add to PATH" box. Run the Python installer again, choose **Modify** → **Next**, tick **Add Python to environment variables**, click **Install**, then reopen PowerShell.

### 2.4 Allow PowerShell to run the tools
Windows blocks some tools by default. Paste this, and if asked, type **Y** and press Enter:
```
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

### 2.5 Install Gemini, the screen-drawing tool, and the Python helpers
Paste these one at a time. Each can take a few minutes. Lots of text scrolling past is normal.
```
npm install -g @google/gemini-cli
```
```
npm install -g playwright
```
```
npx playwright install chromium
```
```
python -m pip install pillow numpy faster-whisper
```

**✅ Check:**
```
gemini --version
```
It prints a number like `0.74.1`.

---

## Part 3. Sign in to Gemini

1. Paste:
   ```
   gemini
   ```
2. It asks how to sign in. Use the arrow keys to pick **Login with Google** and press Enter.
3. Your browser opens. Choose your Google account and click **Allow** / **Sign in**.
4. Go back to PowerShell. You'll see a box where you can type to Gemini.
5. Type `/quit` and press Enter to close it for now.

> Free Google accounts have a daily usage limit. If Gemini says you've hit the limit, wait until the next day, or ask your brother about a paid plan or an API key.

---

## Part 4. Get your own copy of the skill (fork)

1. Sign in at **github.com**.
2. Open **https://github.com/Apexcoreagency/realistic-demo-video-kit**
3. Click **Fork** (top right), then the green **Create fork** button.
4. You now have your own copy at `github.com/YOUR-USERNAME/realistic-demo-video-kit`.

### Download it to your laptop
In PowerShell, paste these one at a time. In the second one, **replace `YOUR-USERNAME`** with your GitHub username:
```
cd $HOME\Documents
```
```
git clone https://github.com/YOUR-USERNAME/realistic-demo-video-kit.git
```

**✅ Check:** open **File Explorer → Documents**. There's a new folder called **realistic-demo-video-kit**.

---

## Part 5. Add your brand

The editor uses your name, colours, fonts and style from one file called **brand.md**.

1. Open the file in Notepad:
   ```
   notepad $HOME\Documents\realistic-demo-video-kit\skills\video-editor\brand\brand.md
   ```
2. Press **Ctrl + A**, then **Ctrl + C** to copy everything.
3. Open **Google AI Studio** (it already knows your business) and paste it in with this message:
   > Fill this in for my business. Keep the same headings and format. Leave a line as ___ if you don't know it.
4. Copy AI Studio's answer, go back to Notepad, press **Ctrl + A**, then **Ctrl + V** to replace the text.
5. Check it, fix anything wrong, then press **Ctrl + S** to save and close Notepad.

⚠️ Your fork is **public**: anyone can read it. Don't put phone numbers, prices, passwords or client names in this file.

### Save your brand to GitHub
The first time only, tell Git who you are (use your name and your GitHub email):
```
git config --global user.name "Your Name"
```
```
git config --global user.email "you@example.com"
```
Then save the brand file to your fork:
```
cd $HOME\Documents\realistic-demo-video-kit
```
```
git add skills/video-editor/brand/brand.md
```
```
git commit -m "Add my brand"
```
```
git push
```
The first time, a GitHub sign-in window pops up. Sign in, and the push finishes.

---

## Part 6. Install the skill into Gemini

```
gemini skills install $HOME\Documents\realistic-demo-video-kit\skills\video-editor --consent
```
```
gemini skills list
```

**✅ Check:** the list shows **video-editor [Enabled]**.

> Changed your brand file later? Run the `gemini skills install ...` command again so Gemini gets the new version.

---

## Part 7. Test it with the demo video (optional, about 3–5 minutes)

```
python $HOME\Documents\realistic-demo-video-kit\skills\video-editor\examples\showcase\build.py
```
When it says `done:`, open this folder in File Explorer:
`Documents\realistic-demo-video-kit\skills\video-editor\examples\showcase\build`
Then play **showcase.mp4**. If you can watch a 32-second demo with phones and a laptop on screen, everything works. 🎉

---

## Part 8. Edit your first video

1. In File Explorer, make a new folder for this video, for example **Videos\my-first-edit**.
2. Put your raw clips in it (for example `clip1.mp4`, `clip2.mp4`).
3. In PowerShell, go into that folder and start Gemini:
   ```
   cd $HOME\Videos\my-first-edit
   ```
   ```
   gemini
   ```
4. If it asks whether to **trust this folder**, choose **Yes**.
5. Type what you want, for example:
   > Use the video-editor skill to edit clip1.mp4 and clip2.mp4 into a 60-second TikTok. Show each point with realistic demos.
6. Gemini will ask permission before running each tool. Read what it wants to do and choose **Allow**. ("Allow always" saves clicks for tools you've already seen.)
7. When it's done, the finished MP4 is in the same folder, along with notes on what it did.

**Always watch the video before you post it.** The editor never posts anything for you.

Tips:
- Better instructions get better videos: say how long, which platform, what to cut and what to show.
- To change something, just say so: *"Make the hook shorter"* or *"Use a different clip at 0:12"*.
- Keep your laptop plugged in. Rendering works the laptop hard and can take a few minutes.

---

## Part 9. Getting updates

When the original skill gets better, get the new version like this:

1. On **your fork** on GitHub, click **Sync fork**, then **Update branch**.
2. In PowerShell:
   ```
   cd $HOME\Documents\realistic-demo-video-kit
   ```
   ```
   git pull
   ```
   ```
   gemini skills install $HOME\Documents\realistic-demo-video-kit\skills\video-editor --consent
   ```

Your brand file is safe: updates never change it.

---

## If something goes wrong

| What you see | What to do |
|---|---|
| `... is not recognized as the name of a cmdlet` | Close PowerShell, open it again, and retry. If it still fails, redo that tool's install step. |
| `running scripts is disabled on this system` | Do step 2.4 again. |
| `python` opens the Microsoft Store | See the note under step 2.3. |
| `Playwright not found` | Run `npm install -g playwright` then `npx playwright install chromium`. |
| `git push` says permission denied | Make sure you cloned **your fork** (your username in the link), not the original. |
| Gemini says the usage limit is reached | Wait until tomorrow, or set up a paid plan. |
| Something else | Copy the red error text and paste it into Gemini or AI Studio and ask what it means, or send it to your brother. |
