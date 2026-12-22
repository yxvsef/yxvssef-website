# yxvssef.com

Animated portfolio (particle hero, parallax cards, marquee, tilt/spotlight cards,
scroll reveal, magnetic buttons) + free tools + local smart AI search + bilingual SEO blog.
Service cards link to the quote form and preselect the chosen service
(also via `?service=Web%20design#quote`). No external assets or AI APIs.

## Publish a blog article (easy)

1. Copy `blog/posts/_template.md.txt` to `blog/posts/my-article.en.md` (and `.es.md` for Spanish).
2. Fill title, slug, translation slug, date, category, description and body (Markdown: `## headings`, `- lists`, `**bold**`, `[links](/best-ai-tools.html)`).
3. Commit/push the `.md` files to GitHub. The **Build blog** GitHub Action runs `blog/build.py`, generates the HTML pages, `blog/rss.xml` and `sitemap.xml`, and commits them back. GitHub Pages then deploys automatically.
4. Local alternative: `python3 blog/build.py`.

**Important:** always upload the whole `blog/posts/` folder together with `blog/build.py`.
If `blog/posts/` is missing/empty, `build.py` fails on purpose and writes nothing,
so a partial upload can never wipe the live blog index, RSS or sitemap again.

No CMS, no database, no monthly cost. Articles are plain Markdown in the repo, so they are portable and versioned. Publishing 3–10/day = adding 3–10 Markdown files (×2 with translation).

## SEO

Canonical, hreflang ES/EN, Open Graph, Article JSON-LD, RSS (`/blog/rss.xml`), sitemap and robots. Submit `https://yxvssef.com/sitemap.xml` in Google Search Console once HTTPS is live.

Publish free with GitHub Pages + custom domain `yxvssef.com`.
Upload checklist: `index.html`, `best-ai-tools.html`, `404.html`, `logo.svg`,
`logo-mark.svg`, `robots.txt`, `sitemap.xml`, the whole `blog/` folder
(including `blog/posts/*.md`) and `.github/workflows/build-blog.yml`.
