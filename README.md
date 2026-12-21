# yxvssef.com — portfolio website

Static site, no build step, no dependencies, no extra cost:
`index.html` (portfolio + quote form), `best-ai-tools.html` (SEO AI tools
comparator by category), `logo.svg` + `logo-mark.svg` (brand logo — **yxvssef**, matching the
domain), `robots.txt` and `sitemap.xml` for Google indexing.
Ultra portfolio design: animated aurora + starfield, huge typography, six
services (web design, programming, apps/custom tools, bug hunting & QA,
Spanish ↔ English ↔ Arabic translation, and custom work), a free-tools hub
(CV Analyzer, Reaction & Aim Trainer, crosshair overlays, key visualizer),
selected work with live demos, open-source contributions, process, crypto
donations and a big contact section. The AI page compares ChatGPT, Claude,
Gemini, Perplexity and specialist coding/image/video/voice/design/translation
tools with category filters, search and a 3-tool comparator. It deliberately
lists no prices (plans change); every card links to the official product.

**Quote form (`#quote`)** — no backend and nothing stored: the visitor picks a
service (translation shows a from/to language pair), budget, timeline and
project details, sees a live preview, then sends via a pre-filled GitHub issue
(public — the form warns and requires confirmation), by email (`mailto:`, once
`SITE.contactEmail` is set to a real mailbox, e.g. `hello@yxvssef.com`), or
copies the request to paste anywhere. Service/tool cards preselect the form.

All content (stats, services, tools, projects, contributions, steps, donation
addresses, contact email) lives in the `SITE` object at the top of the
`<script>` — edit it and the page updates. Animations respect
`prefers-reduced-motion`.

## Publish for free (recommended: GitHub Pages + custom domain)

1. Create a public repo (e.g. `yxvssef-website`) and upload `index.html`, `best-ai-tools.html`, `logo.svg`, `logo-mark.svg`, `robots.txt` and `sitemap.xml`.
2. Repo → Settings → Pages → Deploy from branch `main`, folder `/ (root)`.
3. In the same Pages settings, set Custom domain: `yxvssef.com` and enable HTTPS.
4. In Nominalia DNS for the domain, add:
   - `A` records for `@` → `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - `CNAME` for `www` → `yxvsef.github.io`
5. Wait for DNS propagation (minutes to a few hours). Done — hosting is free.

After publishing, add the domain to Google Search Console and submit `https://yxvssef.com/sitemap.xml`.

Alternative: if the Nominalia plan already includes hosting, upload the files
to the web root via their file manager / FTP. Same file, nothing to change.

Note the spelling: brand/domain is **yxvssef.com** (logo says yxvssef), GitHub user is **yxvsef**.
