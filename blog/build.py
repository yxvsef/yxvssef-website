#!/usr/bin/env python3
"""Build bilingual SEO blog from Markdown posts. Usage: python3 blog/build.py"""
import html, json, re, sys
from pathlib import Path
from datetime import datetime, timezone
from email.utils import format_datetime
ROOT=Path(__file__).resolve().parent.parent; POSTS=ROOT/'blog/posts'; SITE='https://yxvssef.com'
CSS="""*{box-sizing:border-box}body{margin:0;overflow-x:hidden;font-family:Inter,system-ui,sans-serif;background:#07080d;color:#f5f7ff;line-height:1.65}a{color:#67e8f9;text-decoration:none}.wrap{width:min(900px,92%);margin:auto}header{position:sticky;top:0;background:#07080ddd;backdrop-filter:blur(14px);border-bottom:1px solid #ffffff18}.nav{display:flex;justify-content:space-between;align-items:center;gap:14px;flex-wrap:wrap;padding:14px 0}.nav nav{display:flex;gap:16px;flex-wrap:wrap}.nav nav a{padding:6px 2px}.brand{font-weight:900;color:#fff}.brand b{color:#22d3ee}main{padding:54px 0 70px}.tag{color:#67e8f9;font-weight:800;letter-spacing:.14em;text-transform:uppercase;font-size:.78rem}h1{font-size:clamp(2.2rem,6vw,4rem);line-height:1.05;letter-spacing:-.04em}h2{margin-top:38px}.lead,.muted{color:#b6c0d4}.grid{align-items:start;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(260px,100%),1fr));gap:16px}.card{background:#ffffff0a;border:1px solid #ffffff18;border-radius:20px;padding:22px}.card:hover{border-color:#67e8f988}.btn{display:inline-block;min-height:44px;background:linear-gradient(90deg,#7c3aed,#0891b2);color:#fff;padding:11px 18px;border-radius:999px;font-weight:800}.cta{background:#111827;border:1px solid #67e8f944;border-radius:22px;padding:26px;margin-top:44px}footer{border-top:1px solid #ffffff18;padding:28px 0;color:#94a3b8}li{margin:7px 0}code{background:#ffffff14;padding:2px 6px;border-radius:6px}.filters{display:flex;gap:9px;flex-wrap:wrap;margin:26px 0}.filter{border:1px solid #ffffff2b;background:#ffffff08;color:#e2e8f0;border-radius:999px;padding:10px 18px;cursor:pointer;font-weight:850;min-height:44px}.filter.active{background:linear-gradient(92deg,#7c3aed,#0891b2);border-color:transparent;color:#fff}.card.hide{display:none}.card{padding:0;overflow:hidden}.card .pad{padding:22px}.cover{display:block;width:100%;height:auto;aspect-ratio:1200/630;object-fit:cover;background:#111827}.hero-cover{display:block;width:100%;height:auto;aspect-ratio:1200/630;object-fit:cover;border-radius:24px;border:1px solid #ffffff22;margin:24px 0}.langlink{display:inline-block;border:1px solid #67e8f955;border-radius:999px;padding:9px 16px;font-weight:800;margin:6px 0 10px}.card{overflow-wrap:break-word}h1{overflow-wrap:break-word}@media(max-width:560px){main{padding:36px 0 54px}.nav nav{gap:12px;font-size:.95rem}.cta{padding:20px}}"""
def parse(p):
 t=p.read_text(encoding='utf-8'); m=re.match(r'---\n(.*?)\n---\n(.*)',t,re.S)
 if not m: raise ValueError(f'Frontmatter missing: {p}')
 meta={}
 for line in m.group(1).splitlines():
  if ':' in line:
   k,v=line.split(':',1); meta[k.strip()]=v.strip().strip('"')
 missing=[k for k in ('title','slug','lang','date','category','description') if not meta.get(k)]
 if missing: raise ValueError(f"{p.name}: missing frontmatter {', '.join(missing)}")
 if meta['lang'] not in ('en','es'): raise ValueError(f"{p.name}: lang must be en or es")
 if not re.fullmatch(r'[a-z0-9-]+',meta['slug']): raise ValueError(f"{p.name}: bad slug")
 datetime.fromisoformat(meta['date'])
 meta['body']=m.group(2).strip(); meta['file']=p.name; return meta
def md(s):
 out=[]; ul=False
 for raw in s.splitlines():
  line=raw.strip()
  if not line:
   if ul: out.append('</ul>');ul=False
   continue
  line=html.escape(line); line=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',line); line=re.sub(r'\[(.+?)\]\((https?://[^)]+|/[^)]+|\.\./[^)]+)\)',r'<a href="\2">\1</a>',line)
  if line.startswith('## '):
   if ul: out.append('</ul>');ul=False
   out.append(f'<h2>{line[3:]}</h2>')
  elif line.startswith('- '):
   if not ul: out.append('<ul>');ul=True
   out.append(f'<li>{line[2:]}</li>')
  else:
   if ul: out.append('</ul>');ul=False
   out.append(f'<p>{line}</p>')
 if ul: out.append('</ul>')
 return '\n'.join(out)
def page(lang,title,desc,url,body,alt_url=None,jsonld=None,image=None):
 alt=(f'<link rel="alternate" hreflang="{"es" if lang=="en" else "en"}" href="{alt_url}"><link rel="alternate" hreflang="{lang}" href="{url}"><link rel="alternate" hreflang="x-default" href="{url if lang=="en" else alt_url}">') if alt_url else ''
 ld=f'<script type="application/ld+json">{json.dumps(jsonld,ensure_ascii=False)}</script>' if jsonld else ''
 nav='Blog' if lang=='en' else 'Blog'; home='Home' if lang=='en' else 'Inicio'
 return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{url}">{alt}<meta name="robots" content="index,follow,max-image-preview:large"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:type" content="article"><meta property="og:url" content="{url}"><meta property="og:image" content="{image or SITE+'/logo.svg'}"><meta name="twitter:card" content="summary_large_image"><meta property="og:locale" content="{'en_US' if lang=='en' else 'es_ES'}"><link rel="icon" href="/logo-mark.svg"><link rel="alternate" type="application/rss+xml" title="yxvssef Blog" href="/blog/rss.xml"><style>{CSS}</style>{ld}</head><body><header><div class="wrap nav"><a class="brand" href="/">yxv<b>ss</b>ef.com</a><nav><a href="/">{home}</a><a href="/blog/">{nav}</a><a href="/best-ai-tools.html">AI Tools</a><a href="/blog/rss.xml">RSS</a></nav></div></header><main class="wrap">{body}</main><footer><div class="wrap">© 2026 yxvssef · <a href="/blog/rss.xml">RSS</a></div></footer></body></html>'''
_files=sorted(POSTS.glob('*.md')) if POSTS.is_dir() else []
if not _files:
 print('ERROR: no posts in blog/posts/ - refusing to overwrite blog index, RSS and sitemap. Upload blog/posts/*.md first.',file=sys.stderr); sys.exit(1)
posts=[parse(p) for p in _files]
_slugs=[p['slug'] for p in posts]
if len(set(_slugs))!=len(_slugs):
 print('ERROR: duplicate slug(s) in blog/posts/',file=sys.stderr); sys.exit(1)
posts.sort(key=lambda x:x['date'],reverse=True)
# article pages
for p in posts:
 lang=p['lang']; slug=p['slug']; url=f"{SITE}/blog/{slug}.html"; alt=f"{SITE}/blog/{p['translation']}.html" if p.get('translation') in _slugs else None
 langlink=(f'<p><a class="langlink" href="{p["translation"]}.html">{"Leer en español →" if lang=="en" else "Read in English →"}</a></p>') if alt else ''
 cta=('Need a website, tool or AI workflow?' if lang=='en' else '¿Necesitas una web, herramienta o flujo con IA?')
 btn=('Get a quote →' if lang=='en' else 'Pedir presupuesto →')
 cover=f'<img class="hero-cover" src="{html.escape(p["cover"])}" alt="{html.escape(p.get("cover_alt",p["title"]))}" width="1200" height="630">' if p.get('cover') else ''
 body=f'''<p class="tag">{html.escape(p['category'])} · {p['date']}</p><h1>{html.escape(p['title'])}</h1><p class="lead">{html.escape(p['description'])}</p>{cover}{langlink}{md(p['body'])}<div class="cta"><h2>{cta}</h2><p class="muted">yxvssef — design, development, AI tools.</p><a class="btn" href="/#quote">{btn}</a></div>'''
 ld={"@context":"https://schema.org","@type":"Article","headline":p['title'],"description":p['description'],"datePublished":p['date'],"dateModified":p['date'],"inLanguage":lang,"author":{"@type":"Person","name":"yxvssef","url":SITE},"mainEntityOfPage":url,"image":(SITE+p["cover"] if p.get("cover","").startswith("/") else p.get("cover"))}
 (ROOT/'blog'/f'{slug}.html').write_text(page(lang,p['title']+' | yxvssef',p['description'],url,body,alt,ld,(SITE+p['cover'] if p.get('cover','').startswith('/') else p.get('cover'))),encoding='utf-8')
# index
cards=''.join(f'''<article class="card" data-lang="{p['lang']}">{('<a href="'+p['slug']+'.html"><img class="cover" src="'+html.escape(p['cover'])+'" alt="'+html.escape(p.get('cover_alt',p['title']))+'" width="1200" height="630" loading="lazy"></a>') if p.get('cover') else ''}<div class="pad"><p class="tag">{p['lang'].upper()} · {html.escape(p['category'])}</p><h2><a href="{p['slug']}.html">{html.escape(p['title'])}</a></h2><p class="muted">{html.escape(p['description'])}</p><p class="muted">{p['date']}</p></div></article>''' for p in posts)
body=f'''<p class="tag">yxvssef Blog</p><h1>AI, tools & web —<br>without the hype.</h1><p class="lead">Practical guides in English and Spanish. Guías prácticas en español e inglés.</p><div class="filters" role="group" aria-label="Filter by language / Filtrar por idioma"><button class="filter active" type="button" data-f="all">All / Todos</button><button class="filter" type="button" data-f="en">English</button><button class="filter" type="button" data-f="es">Español</button></div><div class="grid">{cards}</div><script>document.querySelectorAll('.filter').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.filter').forEach(x=>x.classList.toggle('active',x===b));document.querySelectorAll('.card[data-lang]').forEach(c=>c.classList.toggle('hide',b.dataset.f!=='all'&&c.dataset.lang!==b.dataset.f))}});</script>'''
ld={"@context":"https://schema.org","@type":"Blog","name":"yxvssef Blog","url":SITE+'/blog/'}
(ROOT/'blog/index.html').write_text(page('en','AI Blog: Tools, Guides & Web Tips | yxvssef','Practical AI guides, tool comparisons and web tips in English and Spanish.',SITE+'/blog/',body,None,ld),encoding='utf-8')
# RSS
items=''
for p in posts:
 dt=datetime.fromisoformat(p['date']).replace(tzinfo=timezone.utc)
 items+=f"<item><title>{html.escape(p['title'])}</title><link>{SITE}/blog/{p['slug']}.html</link><guid isPermaLink='true'>{SITE}/blog/{p['slug']}.html</guid><description>{html.escape(p['description'])}</description><pubDate>{format_datetime(dt)}</pubDate><category>{html.escape(p['category'])}</category></item>"
rss=f'''<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>yxvssef Blog</title><link>{SITE}/blog/</link><atom:link href="{SITE}/blog/rss.xml" rel="self" type="application/rss+xml"/><description>AI tools, guides and web tips in English and Spanish.</description><language>en</language><lastBuildDate>{format_datetime(datetime.fromisoformat(posts[0]['date']).replace(tzinfo=timezone.utc))}</lastBuildDate>{items}</channel></rss>\n'''
(ROOT/'blog/rss.xml').write_text(rss,encoding='utf-8')
# sitemap
urls=[('/', '1.0'),('/best-ai-tools.html','0.9'),('/blog/','0.9')]+[(f"/blog/{p['slug']}.html",'0.8') for p in posts]
today=max(p['date'] for p in posts) if posts else '2026-12-22'
_by={p['slug']:p for p in posts}
def _row(u,pr):
 alts=''
 if u.startswith('/blog/') and u.endswith('.html'):
  p=_by.get(u[6:-5]); tr=_by.get(p.get('translation') or '') if p else None
  if tr:
   other='es' if p['lang']=='en' else 'en'; en=u if p['lang']=='en' else f"/blog/{tr['slug']}.html"
   alts=f'<xhtml:link rel="alternate" hreflang="{p["lang"]}" href="{SITE}{u}"/><xhtml:link rel="alternate" hreflang="{other}" href="{SITE}/blog/{tr["slug"]}.html"/><xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{en}"/>'
 return f'  <url><loc>{SITE}{u}</loc>{alts}<lastmod>{today}</lastmod><priority>{pr}</priority></url>'
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+'\n'.join(_row(u,pr) for u,pr in urls)+'\n</urlset>\n'
(ROOT/'sitemap.xml').write_text(sm,encoding='utf-8')
print(f'Built {len(posts)} posts, blog index, RSS and sitemap.')
