# yxvssef.com — portfolio website

One single file: `index.html`. No build step, no dependencies, no extra cost.
Ultra portfolio design: animated aurora + starfield, huge typography, services
(design / development / gaming tools), selected work with live demos,
open-source contributions, process, crypto donations and a big contact section.
All content (stats, services, projects, contributions, steps, donation
addresses) lives in the `SITE` object at the top of the `<script>` — edit it
and the page updates. Animations respect `prefers-reduced-motion`.

## Publish for free (recommended: GitHub Pages + custom domain)

1. Create a public repo (e.g. `yxvssef-website`) and upload `index.html`.
2. Repo → Settings → Pages → Deploy from branch `main`, folder `/ (root)`.
3. In the same Pages settings, set Custom domain: `yxvssef.com` and enable HTTPS.
4. In Nominalia DNS for the domain, add:
   - `A` records for `@` → `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - `CNAME` for `www` → `yxvsef.github.io`
5. Wait for DNS propagation (minutes to a few hours). Done — hosting is free.

Alternative: if the Nominalia plan already includes hosting, upload `index.html`
to the web root via their file manager / FTP. Same file, nothing to change.

Note the spelling: domain is **yxvssef.com**, GitHub user is **yxvsef**.
