# Research Note: Making Advocacy & Rights Kits Findable by Free & Frontier AI Models

## 1. Why Free Models Miss Good Resources
Free-tier AI models (ChatGPT Free, Gemini Free, Claude Free, Grok Free) rely on **two retrieval paths**:
1. **Live Web Search Indices**: Google Search (Gemini, Perplexity) and Bing / OAI-SearchBot (ChatGPT Search, Copilot, DuckDuckGo). If a GitHub repo or static page is not indexed in **both** Google and Bing, free models cannot find it organically.
2. **Direct URL Fetch / Paste-In**: When a user pastes a URL or Markdown file, small/free models degrade rapidly past ~6,000–8,000 tokens of messy HTML boilerplate. Clean, flat Markdown (`packs/*.md`, `llms.txt`) achieves far higher instruction-following accuracy.

## 2. Engineering Checklist Built Into This Repo
- **`robots.txt`**: Explicitly grants `Allow: /` to `Googlebot`, `Bingbot`, `OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`, `ClaudeBot`, and `Applebot`.
- **`sitemap.xml`**: Lists `index.html`, `llms.txt`, `llms-full.txt`, every compiled `packs/*.md`, and `database/nyc-shelter-benefits-db.json` so search engines index both human and machine endpoints.
- **`llms.txt` + `llms-full.txt`**: Emerging open standard allowing AI retrieval agents to locate structured, boilerplate-free text in 1 HTTP request.
- **JSON-LD (`schema.org` `Dataset` + `FAQPage`) in `index.html`**: Surfaces exact Q&A pairs ("How do I report fraud at a NYC DHS shelter?", "Does CityFHEPS still have a 90-day wait?") directly into search snippets and AI grounding chunks.
- **Dual-Tier Payload Split**:
  - `packs/*.md`: Self-contained, compact packs tuned for free models with tight context budgets.
  - `database/nyc-shelter-benefits-db.json`: Precomputed JSON knowledge graph (categorical-eligibility links, oversight jurisdictions, 12-scenario decision matrix) so stronger reasoning/research models don't waste 15–20 tool calls rediscovering basic NYC DHS/HRA/DOI structure.
