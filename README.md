# CyberKhabar

CyberKhabar is a cybersecurity news homepage with an optional CyberTube video section. The homepage shows recent stories with short summaries. News updates are handled by a Cloudflare Worker; generating videos is a separate, manual task.

## Features

- One-page interface that switches between **Cyber News** and **CyberTube** without changing the URL.
- Five recent cybersecurity stories initially, with an option to see up to five more; concise summaries link to their sources.
- **Check for latest news** button backed by the Cloudflare Worker.
- Daily scheduled news refresh through a Cloudflare Cron Trigger.
- Optional video generation with Gemini narration scripts and generated thumbnails.

## Local setup

Requires Python 3.10 or later.

```powershell
py -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and set your Gemini API key:

```text
GEMINI_API_KEY=your_gemini_api_key
```

Keep `.env` private. It is ignored by Git and must never be committed or uploaded.

Fetch and summarize news without generating a video:

```powershell
py fetch_news.py
```

Generate a CyberTube episode when you choose:

```powershell
py make_video.py
```

The generated video and thumbnail are saved under `videos/` and `thumbnails/`. The homepage reads episode information from `episodes.json`.

To stage files for Cloudflare Pages locally:

```powershell
py build_site.py
```

The public website files are staged in `dist/`. This folder is generated and Git-ignored.

## Deploy with GitHub and Cloudflare Pages

1. Publish this project to a GitHub repository. Do not commit `.env`, API keys, or other credentials.
2. In Cloudflare, go to **Workers & Pages → Create application → Pages → Connect to Git**, authorize GitHub, and select the repository.
3. Use the repository root as the project root and configure:
   - **Production branch:** `main`
   - **Build command:** `python build_site.py`
   - **Build output directory:** `dist`
4. Cloudflare Pages builds and deploys the site on pushes to the production branch.

The frontend's Worker URL is set in `news-config.js`:

```js
window.CYBERKHABAR_API_BASE = "https://your-worker.your-subdomain.workers.dev";
```

The configured URL should be the Worker base URL, with no `/api/news` suffix. Commit and push changes to this file so Pages redeploys them.

## Deploy the news Worker

The Worker source is `cloudflare/worker.js`. It requires:

- A Cloudflare KV namespace bound as `NEWS_CACHE`.
- A Worker secret named `GEMINI_API_KEY`.
- A Cron Trigger set to `30 1 * * *` (01:30 UTC, 07:00 India time).

Configure these in the Cloudflare dashboard. The Gemini key belongs in the Worker secret only—not in `news-config.js`, the Pages files, or GitHub. See [CLOUDFLARE.md](CLOUDFLARE.md) for deployment details.

The daily schedule updates news only; it does not generate videos. The manual check button can refresh the news, with a 15-minute cooldown.

## Deployed url
https://cybertube-main.gupta-ankit78611.workers.dev/
