# TubePilot 🚀

**Claude writes your YouTube script, titles, description and tags — then uploads the video for you.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Give TubePilot a topic. Claude writes a ready-to-record script, 10 title
options, a full description, and tags. When your video file is ready, one
command uploads it to your channel with everything attached. You record
the video; TubePilot automates everything around it.

> **New here from a reel?** Follow the walkthrough below. First script in
> about 5 minutes, copy-paste only.

---

## What you will get

```bash
$ python generate_script.py "5 free AI tools nobody talks about"
INFO: Asking Claude for a script on: 5 free AI tools nobody talks about
Saved output/script.md (742 words)

$ python generate_metadata.py "5 free AI tools nobody talks about"
Saved output/metadata.json
Top title: 5 FREE AI Tools Nobody Talks About
```

- `output/script.md` — hook, sections with [visual directions], call to
  action. See [`examples/sample-script.md`](examples/sample-script.md).
- `output/metadata.json` — 10 titles, description with hashtags, 15 tags.
  See [`examples/sample-metadata.json`](examples/sample-metadata.json).
- Upload: `python upload_video.py video.mp4` → live on your channel
  (private by default, so you review before publishing).

---

## How it works

```mermaid
flowchart LR
    A[Your topic] --> B[generate_script.py]
    A --> C[generate_metadata.py]
    B --> D[output/script.md]
    C --> E[output/metadata.json]
    D --> F[You record the video]
    F --> G[upload_video.py]
    E --> G
    G --> H[Your YouTube channel]
```

---

## Beginner walkthrough

### Step 0 — What you need

- A computer with [Python 3.10+](https://www.python.org/downloads/)
- An [Anthropic API key](https://console.anthropic.com) (Claude)
- For uploading only: a YouTube channel + free Google Cloud account

### Step 1 — Download and install

```bash
git clone https://github.com/bruhphen/tubepilot
cd tubepilot
pip install -r requirements.txt
cp .env.example .env
```

No git? Green **Code** button on GitHub → **Download ZIP** → unzip →
open a terminal in the folder.

### Step 2 — Add your Claude key

Open `.env`, paste your key from console.anthropic.com:

```
ANTHROPIC_API_KEY=sk-ant-...your real key...
```

### Step 3 — Generate your first script

```bash
python generate_script.py "how I learned English with AI"
```

Open `output/script.md` — that's your script. Options:

```bash
python generate_script.py "free AI video" --shorts        # under 60 seconds
python generate_script.py "my topic" --minutes 10 --tone funny
```

### Step 4 — Generate titles, description, tags

```bash
python generate_metadata.py "how I learned English with AI"
```

Open `output/metadata.json`. Pick your favourite of the 10 titles and
move it to the top of the list — the uploader uses the first one.

### Step 5 — Record your video

Phone camera is fine. Read the script, edit however you like, export MP4.

### Step 6 — Upload (one-time Google setup, ~10 minutes)

1. Go to [Google Cloud Console](https://console.cloud.google.com), create
   a project (free).
2. **APIs & Services → Library** → search "YouTube Data API v3" → Enable.
3. **APIs & Services → Credentials → Create credentials → OAuth client ID**
   → Application type: **Desktop app**.
4. Download the JSON, rename it to `client_secret.json`, put it in the
   tubepilot folder.
5. Upload:

```bash
python upload_video.py video.mp4
```

First run opens your browser to log in to your channel. After that, a
token is cached and uploads are one command. The video lands as
**private** — check it in YouTube Studio, then publish. (Why private?
See Honest limits.)

### All-in-one

```bash
python pipeline.py "5 free AI tools" --video video.mp4
```

Script + metadata + upload in one command.

---

## Copy-paste prompts that work well as topics

```
python generate_script.py "I tried every free AI video generator"
python generate_script.py "7 websites that feel illegal to know" --shorts
python generate_script.py "how to start a YouTube channel with only a phone"
python generate_metadata.py "ChatGPT vs Claude for students"
```

Tip: specific beats generic. "Free AI tools" is weak;
"5 free AI tools for students nobody talks about" gives Claude a hook,
an audience, and a promise.

## Configuration

| Setting | Where | Meaning |
|---|---|---|
| `ANTHROPIC_API_KEY` | `.env` | Your Claude key (required) |
| `CLAUDE_MODEL` | `.env` | Default `claude-sonnet-4-5` |
| `privacy_status` | `output/metadata.json` | `private` / `unlisted` / `public` |
| `publish_at` | `output/metadata.json` | ISO time to auto-publish, e.g. `2026-12-25T10:00:00Z` |
| `category_id` | `output/metadata.json` | 22 People & Blogs, 27 Education, 28 Science & Tech |

---

## Honest costs & limits

- **Claude costs a few cents per run** (API tokens). No free tier inside
  this repo; your Anthropic balance pays.
- **YouTube quota:** new Google Cloud projects get 10,000 units/day; one
  upload costs ~1,600 → roughly **6 uploads/day** until Google raises it.
- **Private-lock rule:** uploads from a Google Cloud project Google hasn't
  audited are forced private. Flip to public in YouTube Studio (10
  seconds), or apply for Google's API audit. No code can bypass this —
  anyone promising otherwise is lying.
- Claude drafts are good, not magic. **Check facts** before publishing;
  AI can be confidently wrong.
- TubePilot does not make the video itself (no voiceover/editing/
  thumbnail). Pair it with a video tool — e.g. our
  [Toonforge](https://github.com/bruhphen/toonforge) for animated
  explainers.
- YouTube's policies still apply: no spam, disclose AI-generated content
  where required. Your channel, your responsibility.

---

## Common mistakes

| Problem | Fix |
|---|---|
| `ANTHROPIC_API_KEY is not set` | `.env` missing or key not pasted. Redo Step 2. On Windows check the file isn't `.env.txt`. |
| `Missing client_secret.json` | Step 6 not done, or file named `client_secret (1).json`. Rename exactly. |
| Upload worked but video is private | Expected (Google rule above). Publish from YouTube Studio. |
| `quotaExceeded` error | Daily quota used up. Wait for reset (midnight Pacific) or request more quota. |
| Titles feel generic | Topic too broad. Add audience + number + promise (see prompts above). |
| Script too long/short | Use `--minutes` or `--shorts`. |

## FAQ

**Will this grow my channel automatically?**
No tool can promise that. TubePilot removes the blank-page work (script,
titles, tags, upload) so you publish consistently. Consistency + good
topics is what grows channels.

**Can it upload Shorts?**
Yes — upload a vertical video under 3 minutes; YouTube treats it as a
Short. Use `--shorts` for the script.

**Can I schedule uploads?**
Yes: set `publish_at` in `output/metadata.json`. Video stays private
until that time.

**Is my Google login safe?**
OAuth happens in your browser with Google directly; the token is stored
locally in `token.json` (git-ignored). TubePilot never sees your password.

## Roadmap

- [ ] Thumbnail text ideas in metadata
- [ ] Batch mode: one topic list → a week of scripts
- [ ] Pinned-comment generator

## Tests

```bash
python -m unittest discover tests
```

## License

MIT — do what you want with it.
