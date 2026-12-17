# -*- coding: utf-8 -*-
"""Gera index.html (PT), en/index.html (EN), sitemap.xml e robots.txt.

Uso: python3 build.py
"""
import json
import os
from html import escape as e

from content import BASE_URL, CONTENT, EMAIL, GITHUB, LINKEDIN, NAME

ROOT = os.path.dirname(os.path.abspath(__file__))

ICON_LINKEDIN = '<svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4v11.5H3V9.75zm6.5 0h3.83v1.57h.05c.53-1 1.84-2.07 3.78-2.07 4.04 0 4.79 2.66 4.79 6.12v5.88h-4v-5.2c0-1.24-.02-2.84-1.73-2.84-1.73 0-2 1.35-2 2.75v5.29h-4V9.75z"/></svg>'
ICON_GITHUB = '<svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M12 .5a11.5 11.5 0 0 0-3.64 22.41c.58.1.79-.25.79-.56v-2c-3.2.7-3.88-1.37-3.88-1.37-.52-1.33-1.28-1.69-1.28-1.69-1.05-.71.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.7 1.26 3.36.96.1-.75.4-1.26.73-1.55-2.55-.29-5.24-1.28-5.24-5.69 0-1.26.45-2.28 1.19-3.09-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.78 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.76.11 3.05.74.81 1.19 1.83 1.19 3.09 0 4.42-2.69 5.39-5.25 5.68.41.36.78 1.06.78 2.14v3.17c0 .31.21.67.8.56A11.5 11.5 0 0 0 12 .5z"/></svg>'
ICON_MAIL = '<svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'
ICON_DOWNLOAD = '<svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12m0 0 4-4m-4 4-4-4M5 21h14"/></svg>'


def page_urls(lang):
    """(caminho relativo p/ raiz, URL absoluta própria, URL PT, URL EN)."""
    pt = BASE_URL + "/"
    en = BASE_URL + "/en/"
    return ("../" if lang == "en" else "", en if lang == "en" else pt, pt, en)


def person_jsonld(c, lang, self_url):
    data = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": NAME,
        "jobTitle": "Software Engineer" if lang == "en" else "Engenheira de Software",
        "description": c["description"],
        "url": self_url,
        "sameAs": [LINKEDIN, GITHUB],
        "worksFor": {"@type": "Organization", "name": "Cielo"},
        "alumniOf": [
            {"@type": "CollegeOrUniversity", "name": "Instituto Infnet"},
            {"@type": "CollegeOrUniversity", "name": "Universidade Cesumar"},
        ],
        "knowsAbout": c["core"] + ["Pix", "Open Finance"],
        "knowsLanguage": ["pt-BR", "en"],
        "inLanguage": c["html_lang"],
    }
    return json.dumps(data, ensure_ascii=False, indent=2)


def render(lang):
    c = CONTENT[lang]
    other = "en" if lang == "pt" else "pt"
    root, self_url, pt_url, en_url = page_urls(lang)
    pt_href = "./" if lang == "pt" else "../"
    en_href = "en/" if lang == "pt" else "./"

    nav = "".join(f'<a href="#{i}">{e(t)}</a>' for i, t in c["nav"])
    stats = "".join(f'<li><strong>{e(a)}</strong><span>{e(b)}</span></li>' for a, b in c["stats"])

    exp = ""
    for it in c["experience"]:
        bullets = "".join(f"<li>{e(b)}</li>" for b in it["bullets"])
        exp += f"""
        <li class="tl-item">
          <article>
            <header>
              <h3>{e(it['role'])} <span class="at">· {e(it['company'])}</span></h3>
              <p class="period">{e(it['period'])}</p>
            </header>
            <ul class="bullets">{bullets}</ul>
          </article>
        </li>"""

    core = "".join(f'<li class="chip chip-core">{e(s)}</li>' for s in c["core"])
    groups = ""
    for title, items in c["skill_groups"]:
        chips = "".join(f'<li class="chip">{e(s)}</li>' for s in items)
        groups += f'<div class="skill-group"><h3>{e(title)}</h3><ul class="chips">{chips}</ul></div>'

    soft = "".join(f'<li class="chip chip-soft">{e(s)}</li>' for s in c["soft"])

    edu = "".join(
        f'<li class="card"><h3>{e(d)}</h3><p>{e(i)}</p><p class="period">{e(p)}</p></li>'
        for d, i, p in c["education"]
    )
    comm = "".join(f"<li>{e(b)}</li>" for b in c["community"])
    langs = "".join(
        f'<li class="card"><h3>{e(n)}</h3><p>{e(l)}</p></li>' for n, l in c["languages"]
    )

    alt_href = en_href if lang == "pt" else pt_href
    alt_lang = other

    return f"""<!DOCTYPE html>
<html lang="{c['html_lang']}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{e(c['title'])}</title>
  <meta name="description" content="{e(c['description'])}">
  <meta name="author" content="{NAME}">
  <meta name="theme-color" content="#0f172a">
  <link rel="canonical" href="{self_url}">
  <link rel="alternate" hreflang="pt-BR" href="{pt_url}">
  <link rel="alternate" hreflang="en" href="{en_url}">
  <link rel="alternate" hreflang="x-default" href="{pt_url}">
  <meta property="og:type" content="profile">
  <meta property="og:title" content="{e(c['title'])}">
  <meta property="og:description" content="{e(c['description'])}">
  <meta property="og:url" content="{self_url}">
  <meta property="og:locale" content="{c['og_locale']}">
  <meta property="og:site_name" content="{NAME}">
  <meta property="og:image" content="{BASE_URL}/assets/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{NAME} — Software Engineer · Mobile">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{BASE_URL}/assets/og-image.png">
  <meta name="twitter:title" content="{e(c['title'])}">
  <meta name="twitter:description" content="{e(c['description'])}">
  <link rel="icon" type="image/svg+xml" href="{root}favicon.svg">
  <link rel="icon" type="image/png" sizes="96x96" href="{root}favicon-96x96.png">
  <link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{root}assets/style.css">
  <script>document.documentElement.classList.add('js');</script>
  <script type="application/ld+json">
{person_jsonld(c, lang, self_url)}
  </script>
</head>
<body data-lang="{lang}" data-pt="{pt_href}" data-en="{en_href}">
  <a class="skip" href="#main">{e(c['skip'])}</a>

  <nav class="topnav" aria-label="Menu">
    <div class="topnav-in">
      <a class="brand" href="#top">{NAME}</a>
      <div class="links">{nav}</div>
      <div class="lang" role="group" aria-label="{e(c['switch_label'])}">
        <a href="{pt_href}" hreflang="pt-BR" lang="pt-BR" data-set-lang="pt" {'aria-current="true"' if lang == 'pt' else ''}>PT</a>
        <a href="{en_href}" hreflang="en" lang="en" data-set-lang="en" {'aria-current="true"' if lang == 'en' else ''}>EN</a>
      </div>
    </div>
  </nav>

  <div class="alt-banner" id="altBanner" hidden>
    <span>{e(c['alt_banner'])}</span>
    <a href="{alt_href}" hreflang="{alt_lang if alt_lang == 'en' else 'pt-BR'}" data-set-lang="{alt_lang}">{e(c['alt_banner_link'])}</a>
    <button type="button" id="altClose" aria-label="Fechar / Close">×</button>
  </div>

  <header class="hero" id="top">
    <div class="hero-in">
      <p class="eyebrow">{e(c['role'])}</p>
      <h1>{NAME}</h1>
      <p class="lead">{e(c['summary'])}</p>
      <div class="cta">
        <button type="button" class="btn btn-primary" id="cvBtn" title="{e(c['cta_cv_hint'])}">{ICON_DOWNLOAD}{e(c['cta_cv'])}</button>
        <a class="btn" href="{LINKEDIN}" target="_blank" rel="noopener me">{ICON_LINKEDIN}LinkedIn</a>
        <a class="btn" href="{GITHUB}" target="_blank" rel="noopener me">{ICON_GITHUB}GitHub</a>
        <a class="btn" href="mailto:{EMAIL}">{ICON_MAIL}{e(c['cta_email'])}</a>
      </div>
      <ul class="stats">{stats}</ul>
    </div>
  </header>

  <main id="main">
    <section id="experience" aria-labelledby="h-exp">
      <h2 id="h-exp">{e(c['h_experience'])}</h2>
      <ol class="timeline">{exp}
      </ol>
    </section>

    <section id="skills" aria-labelledby="h-skills">
      <h2 id="h-skills">{e(c['h_skills'])}</h2>
      <p class="core-label">{e(c['core_label'])}</p>
      <ul class="chips chips-core">{core}</ul>
      <div class="skill-groups">{groups}</div>
      <h3 class="sub">{e(c['h_soft'])}</h3>
      <ul class="chips">{soft}</ul>
    </section>

    <section id="education" aria-labelledby="h-edu">
      <h2 id="h-edu">{e(c['h_education'])}</h2>
      <ul class="grid">{edu}</ul>
      <h3 class="sub">{e(c['h_languages'])}</h3>
      <ul class="grid grid-small">{langs}</ul>
    </section>

    <section id="community" aria-labelledby="h-comm">
      <h2 id="h-comm">{e(c['h_community'])}</h2>
      <article class="card">
        <h3>{e(c['community_title'])}</h3>
        <p class="period">{e(c['community_role'])}</p>
        <ul class="bullets">{comm}</ul>
      </article>
    </section>

    <section id="contact" aria-labelledby="h-contact">
      <h2 id="h-contact">{e(c['h_contact'])}</h2>
      <p class="contact-text">{e(c['contact_text'])}</p>
      <div class="cta cta-contact">
        <a class="btn btn-primary" href="mailto:{EMAIL}">{ICON_MAIL}{EMAIL}</a>
        <a class="btn" href="{LINKEDIN}" target="_blank" rel="noopener me">{ICON_LINKEDIN}LinkedIn</a>
        <a class="btn" href="{GITHUB}" target="_blank" rel="noopener me">{ICON_GITHUB}GitHub</a>
      </div>
    </section>
  </main>

  <footer>
    <p>© 2026 · {NAME} · {e(c['footer'])}</p>
  </footer>

  <script src="{root}assets/main.js" defer></script>
</body>
</html>
"""


def main():
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(render("pt"))
    os.makedirs(os.path.join(ROOT, "en"), exist_ok=True)
    with open(os.path.join(ROOT, "en", "index.html"), "w", encoding="utf-8") as f:
        f.write(render("en"))

    sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url>
    <loc>{BASE_URL}/</loc>
    <xhtml:link rel="alternate" hreflang="pt-BR" href="{BASE_URL}/"/>
    <xhtml:link rel="alternate" hreflang="en" href="{BASE_URL}/en/"/>
  </url>
  <url>
    <loc>{BASE_URL}/en/</loc>
    <xhtml:link rel="alternate" hreflang="pt-BR" href="{BASE_URL}/"/>
    <xhtml:link rel="alternate" hreflang="en" href="{BASE_URL}/en/"/>
  </url>
</urlset>
"""
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap)
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n")
    print("OK: index.html, en/index.html, sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
