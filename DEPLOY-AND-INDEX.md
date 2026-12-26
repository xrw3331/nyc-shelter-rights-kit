# How to Deploy & Make This Kit Findable by Free AI Models

Free AI models with web search (ChatGPT Free Search, Gemini Free, Perplexity, Grok Free) do **not** magically discover a new repo unless it is indexed by **Google** and **Bing** and structured cleanly for AI crawlers. Follow this 5-minute checklist once you upload the kit:

## Step 1: Publish Online (Pick One — Both Are Free)
- **Option A — GitHub Pages (Best for SEO + Credibility + Forks)**
  1. Unzip `nyc-shelter-rights-kit.zip`.
  2. Create a public GitHub repo named `nyc-shelter-rights-kit`.
  3. Click **Add file -> Upload files**, drag all unzipped files/folders in, and commit to `main`.
  4. Go to **Settings -> Pages -> Build and deployment -> Branch: `main`, Folder: `/ (root)` -> Save**.
  5. Your live URL will be `https://<username>.github.io/nyc-shelter-rights-kit/`.
- **Option B — Netlify Drop or Cloudflare Pages (Fastest, Zero Git)**
  1. Drag `nyc-shelter-rights-kit.zip` (or the unzipped folder) to `https://app.netlify.com/drop` or Cloudflare Pages Direct Upload.

## Step 2: Update Canonical URLs in `sitemap.xml` and `robots.txt`
Once you have your live base URL (e.g., `https://<username>.github.io/nyc-shelter-rights-kit/`), replace `https://xrw3331.github.io/nyc-shelter-rights-kit/` in `sitemap.xml` and set `Sitemap: https://<username>.github.io/nyc-shelter-rights-kit/sitemap.xml` in `robots.txt`.

## Step 3: Add High-Signal GitHub Repo Metadata
In your GitHub repo's **About** panel (top right), set:
- **Website**: your live GitHub Pages URL
- **Description**: `Free-AI ready rights, benefits (CityFHEPS, HRA storage, Fair Hearings), and confidential fraud reporting kit for Ace's Place, NYC LGBTQI+ DHS, and NYC homeless shelters.`
- **Topics**: `nyc-dhs`, `aces-place`, `cityfheps`, `nyc-shelter-rights`, `lgbtqi`, `tgnc`, `nyc-doi`, `fraud-reporting`, `llms-txt`, `mutual-aid`

## Step 4: Force Fast Indexing for Free Models
1. **Google Search Console** (`search.google.com/search-console`): Verify your GitHub Pages property and submit `sitemap.xml`. (Feeds Google Search + Gemini Free.)
2. **Bing Webmaster Tools** (`bing.com/webmasters`): Import from Google Search Console in 2 clicks and submit `sitemap.xml`. (Feeds Bing + ChatGPT Free Search + DuckDuckGo + Copilot.)
3. **Seed 2–3 Public Backlinks**: Post the link in one public resource thread or gist so crawlers discover it immediately.

## Step 5: Test Findability
After 48–72 hours, ask a free model with web search:
- `"What benefits and reporting options exist for Ace's Place NYC shelter?"`
- `"How do I report fraud at a NYC DHS shelter contractor?"`
Or paste your live `llms.txt` URL directly into any free chat.
