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

## Contact, prices and trust

Direct contact: **hello@yxvssef.com** (hero, quote section, footer and AI page).
The quote form validates contact/project, then opens the visitor's email app
addressed to hello@yxvssef.com with a prefilled subject/body — nothing is sent
until they press send there. "Copy request" copies the same text as a fallback.
No public GitHub issue is created anymore.

Service cards show indicative starting prices and timelines (web design from
€149 / 3–7 days, development & AI from €199, apps/tools from €249, authorized
bug hunting & QA from €79, translation from €0.06/word). The final fixed quote
(scope, price, deadline) is agreed before starting. Trust is built with the
4-step process (clear quote, direct builder contact, progress previews,
launch + handover) and real open-source proof — no invented testimonials.

## Client-first positioning (local redesign, not published)

Inspired by competitor patterns (clear offer, starting prices, deadlines,
fixed quote, FAQ, direct email, real proof) while keeping the animated
yxvssef impact with a more professional indigo/sky/teal palette.
Home order: hero for clients → proof strip → services & prices → cases →
process → monetizable ES/EN blog (partnerships/sponsored content, clearly
labelled) → free tools/AI finder as proof → FAQ → quote by email → support.
No invented testimonials, clients or metrics. Blog articles now include
author box, disclosure, related articles, service CTA with prices and a
partnership contact; the blog index includes topics and a partnership box.
