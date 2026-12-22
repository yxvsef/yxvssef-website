#!/usr/bin/env python3
"""Build bilingual SEO blog from Markdown posts. Usage: python3 blog/build.py"""
import html, json, re
from pathlib import Path
from datetime import datetime, timezone
from email.utils import format_datetime
ROOT=Path(__file__).resolve().parent.parent; POSTS=ROOT/'blog/posts'; SITE='https://yxvssef.com'
CSS="""*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,sans-serif;background:#07080d;color:#f5f7ff;line-height:1.65}a{color:#67e8f9;text-decoration:none}.wrap{width:min(900px,92%);margin:auto}header{position:sticky;top:0;background:#07080ddd;backdrop-filter:blur(14px);border-bottom:1px solid #ffffff18}.nav{display:flex;justify-content:space-between;padding:16px 0}.brand{font-weight:900;color:#fff}.brand b{color:#22d3ee}main{padding:54px 0 70px}.tag{color:#67e8f9;font-weight:800;letter-spacing:.14em;text-transform:uppercase;font-size:.78rem}h1{font-size:clamp(2.2rem,6vw,4rem);line-height:1.05;letter-spacing:-.04em}h2{margin-top:38px}.lead,.muted{color:#b6c0d4}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}.card{background:#ffffff0a;border:1px solid #ffffff18;border-radius:20px;padding:22px}.card:hover{border-color:#67e8f988}.btn{display:inline-block;background:linear-gradient(90deg,#7c3aed,#0891b2);color:#fff;padding:11px 18px;border-radius:999px;font-weight:800}.cta{background:#111827;border:1px solid #67e8f944;border-radius:22px;padding:26px;margin-top:44px}footer{border-top:1px solid #ffffff18;padding:28px 0;color:#94a3b8}li{margin:7px 0}code{background:#ffffff14;padding:2px 6px;border-radius:6px}"""
def parse(p):
 t=p.read_text(encoding='utf-8'); m=re.match(r'---\n(.*?)\n---\n(.*)',t,re.S)
 if not m: raise ValueError(f'Frontmatter missing: {p}')
 meta={}
 for line in m.group(1).splitlines():
  if ':' in line:
   k,v=line.split(':',1); meta[k.strip()]=v.strip().strip('"')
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
def page(lang,title,desc,url,body,alt_url=None,jsonld=None):
 alt=f'<link rel="alternate" hreflang="{"es" if lang=="en" else "en"}" href="{alt_url}">' if alt_url else ''
 ld=f'<script type="application/ld+json">{json.dumps(jsonld,ensure_ascii=False)}</script>' if jsonld else ''
 nav='Blog' if lang=='en' else 'Blog'; home='Home' if lang=='en' else 'Inicio'
 return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{url}">{alt}<meta name="robots" content="index,follow,max-image-preview:large"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:type" content="article"><meta property="og:url" content="{url}"><link rel="icon" href="/logo-mark.svg"><link rel="alternate" type="application/rss+xml" title="yxvssef Blog" href="/blog/rss.xml"><style>{CSS}</style>{ld}</head><body><header><div class="wrap nav"><a class="brand" href="/">yxv<b>ss</b>ef.com</a><nav><a href="/">{home}</a> &nbsp; <a href="/blog/">{nav}</a> &nbsp; <a href="/best-ai-tools.html">AI Tools</a></nav></div></header><main class="wrap">{body}</main><footer><div class="wrap">© 2026 yxvssef · <a href="/blog/rss.xml">RSS</a></div></footer></body></html>'''
posts=[parse(p) for p in sorted(POSTS.glob('*.md'))]
posts.sort(key=lambda x:x['date'],reverse=True)
# article pages
for p in posts:
 lang=p['lang']; slug=p['slug']; url=f"{SITE}/blog/{slug}.html"; alt=f"{SITE}/blog/{p['translation']}.html" if p.get('translation') else None
 cta=('Need a website, tool or AI workflow?' if lang=='en' else '¿Necesitas una web, herramienta o flujo con IA?')
 btn=('Get a quote →' if lang=='en' else 'Pedir presupuesto →')
 body=f'''<p class="tag">{html.escape(p['category'])} · {p['date']}</p><h1>{html.escape(p['title'])}</h1><p class="lead">{html.escape(p['description'])}</p>{md(p['body'])}<div class="cta"><h2>{cta}</h2><p class="muted">yxvssef — design, development, AI tools.</p><a class="btn" href="/#quote">{btn}</a></div>'''
 ld={"@context":"https://schema.org","@type":"Article","headline":p['title'],"description":p['description'],"datePublished":p['date'],"dateModified":p['date'],"inLanguage":lang,"author":{"@type":"Person","name":"yxvssef","url":SITE},"mainEntityOfPage":url}
 (ROOT/'blog'/f'{slug}.html').write_text(page(lang,p['title']+' | yxvssef',p['description'],url,body,alt,ld),encoding='utf-8')
# index
cards=''.join(f'''<article class="card"><p class="tag">{p['lang'].upper()} · {html.escape(p['category'])}</p><h2><a href="{p['slug']}.html">{html.escape(p['title'])}</a></h2><p class="muted">{html.escape(p['description'])}</p><p class="muted">{p['date']}</p></article>''' for p in posts)
body=f'''<p class="tag">yxvssef Blog</p><h1>AI, tools & web —<br>without the hype.</h1><p class="lead">Practical guides in English and Spanish. Guías prácticas en español e inglés.</p><div class="grid">{cards}</div>'''
ld={"@context":"https://schema.org","@type":"Blog","name":"yxvssef Blog","url":SITE+'/blog/'}
(ROOT/'blog/index.html').write_text(page('en','AI Blog: Tools, Guides & Web Tips | yxvssef','Practical AI guides, tool comparisons and web tips in English and Spanish.',SITE+'/blog/',body,None,ld),encoding='utf-8')
# RSS
items=''
for p in posts:
 dt=datetime.fromisoformat(p['date']).replace(tzinfo=timezone.utc)
 items+=f"<item><title>{html.escape(p['title'])}</title><link>{SITE}/blog/{p['slug']}.html</link><guid>{SITE}/blog/{p['slug']}.html</guid><description>{html.escape(p['description'])}</description><pubDate>{format_datetime(dt)}</pubDate><category>{html.escape(p['category'])}</category></item>"
rss=f'''<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>yxvssef Blog</title><link>{SITE}/blog/</link><description>AI tools, guides and web tips in English and Spanish.</description><language>en-es</language>{items}</channel></rss>'''
(ROOT/'blog/rss.xml').write_text(rss,encoding='utf-8')
# sitemap
urls=[('/', '1.0'),('/best-ai-tools.html','0.9'),('/blog/','0.9')]+[(f"/blog/{p['slug']}.html",'0.8') for p in posts]
today=max(p['date'] for p in posts) if posts else '2026-12-22'
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+'\n'.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod><priority>{pr}</priority></url>' for u,pr in urls)+'\n</urlset>\n'
(ROOT/'sitemap.xml').write_text(sm,encoding='utf-8')
print(f'Built {len(posts)} posts, blog index, RSS and sitemap.')
