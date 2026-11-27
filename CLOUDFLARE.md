# CyberKhabar deployment

The single-page site switches between Cyber News and CyberTube without changing the URL. The Cloudflare Worker handles RSS fetching and Gemini summaries. The Gemini key is stored as a Worker secret; it is never included in the website files. Scheduled news checks do not generate videos.

Install Node.js LTS first; it provides `npm` and `npx`, which the Wrangler commands below use.

## 1. Configure and deploy the news Worker

From the project directory, create a KV namespace:

```powershell
npx wrangler kv namespace create NEWS_CACHE --config cloudflare/wrangler.toml
```

Copy the returned namespace ID into `cloudflare/wrangler.toml`, replacing `REPLACE_WITH_KV_NAMESPACE_ID`.

Log in, set the Gemini API key as a secret, and deploy:

```powershell
npx wrangler login
npx wrangler secret put GEMINI_API_KEY --config cloudflare/wrangler.toml
npx wrangler deploy --config cloudflare/wrangler.toml
```

The Worker URL is printed after deployment. It serves `/api/news` and `/api/check`. Its daily scheduled check runs at 01:30 UTC (07:00 India time). The on-page manual check is limited to one successful refresh per 15 minutes.

## 2. Connect and deploy the website

Set `window.CYBERKHABAR_API_BASE` in `news-config.js` to the Worker URL, for example:

```js
window.CYBERKHABAR_API_BASE = "https://cyberkhabar-news-api.YOUR-SUBDOMAIN.workers.dev";
```

Build the public files and create/deploy the Cloudflare Pages project:

```powershell
py build_site.py
npx wrangler pages project create cyberkhabar
npx wrangler pages deploy dist --project-name cyberkhabar
```

After deployment, open CyberKhabar and press **Check for latest news** once to populate the cache immediately. Subsequent refreshes run daily automatically. `build_site.py` stages the homepage, episode metadata, video, and thumbnail files; it does not copy `.env` or Python source files.

## Local use

Run `py fetch_news.py` to create/update `news.json` locally without generating a video. Run `py make_video.py` only when you want a new CyberTube episode; the homepage reads the updated `episodes.json` when the CyberTube tab is selected.
