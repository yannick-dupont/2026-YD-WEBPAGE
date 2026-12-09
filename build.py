#!/usr/bin/env python3
"""Generate the static site from content/site.json + content/contact.json.

Usage:  python3 build.py
Edit the content files (or the HOME data below), re-run, commit. No dependencies.
"""
import hashlib, html, json, os, re, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = json.load(open(os.path.join(ROOT, "content", "site.json"), encoding="utf-8"))
CONTACT = json.load(open(os.path.join(ROOT, "content", "contact.json"), encoding="utf-8"))
G = SITE["graphics"]
URL = "https://yannickdupont.com"
MAIL = CONTACT["email"]
LINKEDIN = CONTACT["linkedin"]
ETSY = CONTACT["etsy"]

HOME = {
    "bio": [
        "Bilingual.",
        "Bicontinental.",
        "Borderline obsessed with the question <em>“why isn’t this more human?”</em>",
        "I’ve lived in the gaps, between physical and digital, between a child’s curiosity and a curriculum’s rigidity, between a wild idea on a whiteboard and a product used by a million people.",
        "Some people manage products.",
        "I tend to haunt them, lurking in classrooms, cornering teachers, ripping apart assumptions until something true and useful emerges.",
        "I’ve been a LEGO designer, an innovation director, an AI wrangler, and a card game inventor, and honestly?",
        "That chaos is the whole point.",
        "The through-line isn’t education or technology, it’s the stubborn belief that the gap between “this is fine” and “this is extraordinary” is always, always worth crossing.",
    ],
    "awards": [
        ("Danish Design Awards", "LEGO Education SPIKE Prime, December 2020"),
        ("New York Design Awards", "LEGO Education WeDo 2.0, June 2020"),
        ("Worlddidac Award", "LEGO Education WeDo 2.0, January 2016"),
    ],
    "events": [
        ("CES 2016", "Launch of LEGO Education WeDo 2.0, 2016"),
        ("China Technology Fair", "Launch of LEGO Education WeDo 2.0, 2016"),
        ("Russian Design Fair", "Launch of LEGO Education Spike Prime, 2019"),
    ],
}

e = html.escape


def versioned(rel):
    """Append a content hash so browsers fetch the file again whenever it changes."""
    digest = hashlib.sha1(open(os.path.join(ROOT, rel.lstrip("/")), "rb").read()).hexdigest()[:10]
    return f"{rel}?v={digest}"


CSS = versioned("/assets/css/style.css")
JS = versioned("/assets/js/main.js")
DEFAULT_DESC = "Yannick Dupont — bilingual, bicontinental product manager, LEGO designer, innovation director and card game inventor."


def page(path, title, body, *, desc=DEFAULT_DESC, active="", image=None):
    full_title = f"{title} – Yannick Dupont" if title else "Yannick Dupont"
    og = URL + (image or "/assets/img/og.jpg")
    nav = "".join(
        f'<a href="{href}"{" aria-current=page" if key == active else ""}>{label}</a>'
        for key, href, label in [("home", "/", "Home"), ("portfolio", "/portfolio/", "Portfolio"), ("blog", "/blog/", "Blog"), ("contact", "/contact-me/", "Contact me")]
    )
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{URL}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{og}">
<meta property="og:url" content="{URL}{path}">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="application/rss+xml" title="Yannick Dupont — Blog" href="/feed.xml">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Kanit:wght@100;200;300;400;500;600;700&family=Roboto+Mono:wght@300;400&family=Roboto:ital,wght@0,400;0,500;1,400&display=swap">
<link rel="stylesheet" href="{CSS}">
<script>try{{var t=localStorage.getItem('yd-theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head>
<body>
<a class="skip" href="#main">Skip to the content</a>
<header class="site-header">
  <a class="logo" href="/" aria-label="Yannick Dupont — home"><img src="{G['logo']}" alt="" width="81" height="40"></a>
  <nav class="main-nav" aria-label="Main">{nav}</nav>
  <div class="header-tools">
    <button class="theme-toggle" type="button" aria-label="Dark mode" aria-pressed="false"><span class="knob"></span></button>
    <button class="menu-toggle" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="fullscreen-menu"><span></span><span></span><span></span></button>
  </div>
</header>
<div class="fullscreen-menu" id="fullscreen-menu" hidden>
  <nav aria-label="Menu">{nav}</nav>
  <p class="mono"><a href="mailto:{MAIL}">{MAIL}</a></p>
</div>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="footer-box">
    <div>
      <a href="/" class="footer-logo" aria-label="Home"><img src="{G['logo']}" alt="" width="122" height="60" loading="lazy"></a>
      <p class="mono"><a href="mailto:{MAIL}">{MAIL}</a></p>
      <p class="mono"><a href="{LINKEDIN}" target="_blank" rel="noopener">LI.</a></p>
    </div>
    <div>
      <p class="mono big">Montreal, Canada</p>
      <p class="mono big">Billund, Denmark</p>
    </div>
    <div class="footer-hello">
      <p class="display">Really nice to meet you!!</p>
      <p class="mono small">© 2026 Yannick Dupont, All Rights Reserved</p>
    </div>
  </div>
</footer>
<a href="#main" class="to-top" aria-label="Back to top"><svg viewBox="0 0 40 48" aria-hidden="true"><path d="M20 3 3 22h11v23h12V22h11z"/></svg></a>
<script src="{JS}" defer></script>
</body>
</html>
"""
    out = os.path.join(ROOT, "404.html") if path == "/404" else os.path.join(ROOT, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(doc)


def card(g, lazy=True):
    return f"""<article class="card">
  <a href="/portfolio-item/{g['slug']}/" class="card-media" tabindex="-1" aria-hidden="true"><img src="{g['thumb']}" alt="" loading="{'lazy' if lazy else 'eager'}" width="600" height="600"></a>
  <h3 class="card-title"><a href="/portfolio-item/{g['slug']}/">{e(g['title'])}</a></h3>
  <p class="card-cat">{e(', '.join(g['categories']))}</p>
</article>"""


# ---------------- blog: Markdown posts in content/posts/ ----------------
MONTHS = "January February March April May June July August September October November December".split()


def nice_date(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{MONTHS[m - 1]} {d}, {y}"


def inline_md(s):
    """Inline Markdown: images, links, bold, italic, code. Input is escaped first."""
    s = e(s, quote=False)
    s = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", r'<img src="\2" alt="\1" loading="lazy">', s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{m.group(2)}"' + ("" if m.group(2).startswith("/") else ' target="_blank" rel="noopener"') + f">{m.group(1)}</a>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s


def markdown(text):
    """Small Markdown subset: headings, paragraphs, lists, quotes, images, links, bold/italic."""
    out, para, items, kind, quote = [], [], [], None, []

    def flush():
        nonlocal para, items, kind, quote
        if para: out.append(f"<p>{inline_md(' '.join(para))}</p>"); para = []
        if items: out.append(f"<{kind}>" + "".join(f"<li>{inline_md(i)}</li>" for i in items) + f"</{kind}>"); items = []; kind = None
        if quote: out.append(f"<blockquote><p>{inline_md(' '.join(quote))}</p></blockquote>"); quote = []

    for raw in text.splitlines():
        line = raw.strip()
        if not line: flush(); continue
        if m := re.match(r"^(#{2,4})\s+(.*)", line):
            flush(); n = len(m.group(1)); out.append(f"<h{n}>{inline_md(m.group(2))}</h{n}>"); continue
        if m := re.match(r"^!\[([^\]]*)\]\(([^)\s]+)\)$", line):
            flush(); out.append(f'<figure><img src="{m.group(2)}" alt="{e(m.group(1))}" loading="lazy">' + (f"<figcaption>{e(m.group(1))}</figcaption>" if m.group(1) else "") + "</figure>"); continue
        if line.startswith(">"):
            if para or items: flush()
            quote.append(line.lstrip("> ")); continue
        if m := re.match(r"^([-*]|\d+\.)\s+(.*)", line):
            k = "ol" if m.group(1)[0].isdigit() else "ul"
            if para or quote or (kind and kind != k): flush()
            kind = k; items.append(m.group(2)); continue
        if items or quote: flush()
        para.append(line)
    flush()
    return "\n".join(out)


def load_posts():
    posts = []
    folder = os.path.join(ROOT, "content", "posts")
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".md") or name.startswith("_"): continue
        raw = open(os.path.join(folder, name), encoding="utf-8").read()
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
        if not m: raise SystemExit(f"{name}: missing --- front matter ---")
        meta = {}
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1); meta[k.strip()] = v.strip()
        if meta.get("draft", "").lower() == "true": continue
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", name[:-3])
        body = markdown(m.group(2))
        plain = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", body)).split())
        posts.append({
            "title": meta["title"], "date": meta["date"], "category": meta.get("category", ""),
            "tags": meta.get("tags", ""), "image": meta.get("image"), "image_alt": meta.get("image_alt", ""),
            "url": meta.get("url") or f"/blog/{slug}/", "excerpt": meta.get("excerpt") or plain[:180],
            "body": body,
        })
    return sorted(posts, key=lambda p: p["date"], reverse=True)


POSTS = load_posts()


def post_card(p, lazy=True):
    img = f'<img src="{p["image"]}" alt="" loading="{"lazy" if lazy else "eager"}">' if p["image"] else '<span class="post-noimg"></span>'
    return f"""<a class="post-teaser" href="{p['url']}">
  {img}
  <span><span class="mono small">{nice_date(p['date'])}{' · ' + e(p['category']) if p['category'] else ''}</span><span class="post-teaser-title">{e(p['title'])}</span><span class="post-excerpt">{e(p['excerpt'])}</span></span>
</a>"""


def post_teaser():
    return "".join(post_card(p) for p in POSTS[:3])


def hero_title():
    """Bold words pulse heavy→thin in sequence (150 ms apart); '~' marks words that stay thin."""
    words = "I ~am ~a unique creative product ~manager, and I get the S*** done!".split()
    out, n = [], 0
    for w in words:
        if w.startswith("~"):
            out.append(f'<span class="thin" aria-hidden="true">{e(w[1:])}</span>')
        else:
            out.append(f'<span class="pulse" aria-hidden="true" style="--i:{n}"><span class="ghost">{e(w)}</span><span class="live">{e(w)}</span></span>')
            n += 1
    return " ".join(out)


def build_home():
    rows = lambda rs: "".join(f"<li><h4>{e(t)}</h4><p>{e(s)}</p></li>" for t, s in rs)
    featured = [g for g in SITE["grid"] if g["slug"] in ("maple-card-game", "hmh-classcraft", "two-ways-about-it")]
    body = f"""
<section class="hero">
  <div class="hero-text">
    <p class="tagline mono"><span class="square"></span>Hej, I am Yannick!</p>
    <h1 class="hero-title" aria-label="I am a unique creative product manager, and I get the S*** done!">{hero_title()}</h1>
    <a class="btn" href="/portfolio/">View more</a>
  </div>
  <img class="hero-portrait" src="{G['portrait']}" alt="Portrait of Yannick Dupont" width="1200" height="1793">
</section>
<section class="bio wrap">
  {''.join(f'<p>{line}</p>' for line in HOME['bio'])}
</section>
<section class="wrap featured">
  <div class="section-head"><h2>Selected work</h2><a class="mono link-arrow" href="/portfolio/">All projects →</a></div>
  <div class="grid">{''.join(card(g) for g in featured)}</div>
</section>
<section class="recognition" style="--doodles:url('{G['doodles']}')">
  <div class="wrap two-col">
    <div><h2>Awards</h2><p class="lead">Success secret is team work.</p><ul class="list">{rows(HOME['awards'])}</ul></div>
    <div><h2>Events</h2><p class="lead">Always out there communicating.</p><ul class="list">{rows(HOME['events'])}</ul></div>
  </div>
</section>
<section class="wrap blog-teaser">
  <div class="section-head"><h2>From the blog</h2><a class="mono link-arrow" href="/blog/">All posts →</a></div>
  <div class="post-list">{post_teaser()}</div>
</section>"""
    page("/", "", body, active="home")


def build_portfolio():
    pubs = "".join(f'<li><a href="/flipbook/{slug}/">{e(f["title"])}</a></li>' for slug, f in SITE["flipbooks"].items())
    body = f"""
<section class="wrap page-head"><h1>Portfolio</h1></section>
<section class="wrap"><div class="grid">{''.join(card(g, i > 5) for i, g in enumerate(SITE['grid']))}</div></section>
<section class="wrap publications">
  <h2>Publications</h2>
  <p class="lead">Books, guides and magazines — read them online.</p>
  <ul class="pub-list mono">{pubs}</ul>
</section>"""
    page("/portfolio/", "Portfolio", body, active="portfolio",
         desc="Projects by Yannick Dupont: LEGO Education, HMH Classcraft, Maple Card Game, Octopus Orange and more.")


def build_items():
    grid = SITE["grid"]
    for i, g in enumerate(grid):
        it = SITE["items"][g["slug"]]
        imgs = it["gallery"] + it["inline_images"]
        if len(imgs) > 1:
            slides = "".join(
                f'<li><img src="{src}" alt="{e(it["title"])} — image {n + 1} of {len(imgs)}" loading="{"eager" if n == 0 else "lazy"}"></li>'
                for n, src in enumerate(imgs))
            media = f"""<div class="slider" data-slider>
  <ul class="slides" tabindex="0" aria-label="{e(it['title'])} images">{slides}</ul>
  <button class="slider-btn prev" type="button" aria-label="Previous image">←</button>
  <button class="slider-btn next" type="button" aria-label="Next image">→</button>
  <p class="slider-count mono" aria-live="polite"><span data-current>1</span> / {len(imgs)}</p>
</div>"""
        elif imgs:
            media = f'<div class="single-media"><img src="{imgs[0]}" alt="{e(it["title"])}"></div>'
        else:
            media = ""
        pdf = ""
        if it.get("pdf"):
            pdf = f"""<div class="pdf-embed">
  <iframe src="{it['pdf']}#view=FitH" title="{e(it['title'])} — PDF" loading="lazy"></iframe>
  <a class="btn small" href="{it['pdf']}" target="_blank" rel="noopener">Open the PDF</a>
</div>"""
        info = ""
        for row in it["info"]:
            label = {"Compagny": "Company"}.get(row["label"], row["label"])
            if label == row["value"]:
                label = "Client"
            val = f'<a href="{e(row["href"])}" target="_blank" rel="noopener">{e(row["value"])}</a>' if row["href"] else e(row["value"])
            info += f"<div><h6>{e(label)}:</h6><p>{val}</p></div>"
        info += f'<div><h6>Category:</h6><p class="mono">{e(", ".join(g["categories"]))}</p></div>'
        prev_g = grid[i + 1] if i + 1 < len(grid) else None
        next_g = grid[i - 1] if i > 0 else None
        dots = "".join(f'<rect x="{x}" y="{y}" width="4" height="4"/>' for x in (0, 7, 14) for y in (0, 7, 14))
        nav = f"""<nav class="item-nav wrap" aria-label="Projects">
  {f'<a class="prev" href="/portfolio-item/{prev_g["slug"]}/">← Prev</a>' if prev_g else '<span></span>'}
  <a class="all" href="/portfolio/" aria-label="All projects"><svg viewBox="0 0 18 18" aria-hidden="true">{dots}</svg></a>
  {f'<a class="next" href="/portfolio-item/{next_g["slug"]}/">Next →</a>' if next_g else '<span></span>'}
</nav>"""
        body = f"""
<article class="project">
  <header class="wrap page-head"><h1>{e(it['title'])}</h1></header>
  <div class="wrap">{media}</div>
  <div class="wrap project-body">
    <div class="prose"><h2 class="project-title">{e(it['title'])}</h2>{it['body_html']}{pdf}</div>
    <aside class="project-info">{info}</aside>
  </div>
</article>
{nav}"""
        plain = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", it["body_html"])).split())
        page(f"/portfolio-item/{g['slug']}/", it["title"], body, active="portfolio", desc=plain[:155] or it["title"], image=it["thumb"])


def build_blog():
    cats = sorted({p["category"] for p in POSTS if p["category"]})
    filters = ""
    if len(cats) > 1:
        filters = '<div class="blog-filters mono" role="group" aria-label="Filter by category"><button type="button" aria-pressed="true" data-cat="">All</button>' + \
                  "".join(f'<button type="button" aria-pressed="false" data-cat="{e(c)}">{e(c)}</button>' for c in cats) + "</div>"
    cards = "".join(f'<div data-cat="{e(p["category"])}">{post_card(p, i > 3)}</div>' for i, p in enumerate(POSTS))
    body = f"""
<section class="wrap page-head blog-head">
  <h1>Blog</h1>
  <p class="lead">Notes on product, play, learning and the people who make them better.</p>
  {filters}
</section>
<section class="wrap"><div class="post-list" data-blog-list>{cards or '<p class="lead">No posts yet.</p>'}</div></section>"""
    page("/blog/", "Blog", body, active="blog", desc="Blog by Yannick Dupont — product development, learning through play, LEGO Education and more.")

    for i, p in enumerate(POSTS):
        newer = POSTS[i - 1] if i > 0 else None
        older = POSTS[i + 1] if i + 1 < len(POSTS) else None
        tags = f'<p class="tags mono small">{e(p["tags"])}</p>' if p["tags"] else ""
        hero = f'<img class="post-image" src="{p["image"]}" alt="{e(p["image_alt"])}">' if p["image"] else ""
        nav = f"""<nav class="item-nav wrap" aria-label="Posts">
  {f'<a class="prev" href="{older["url"]}">← Older</a>' if older else '<span></span>'}
  <a class="all mono" href="/blog/">All posts</a>
  {f'<a class="next" href="{newer["url"]}">Newer →</a>' if newer else '<span></span>'}
</nav>"""
        body = f"""
<article class="wrap post">
  <p class="mono small">{nice_date(p['date'])}{' · ' + e(p['category']) if p['category'] else ''}</p>
  <h1>{e(p['title'])}</h1>
  {hero}
  <div class="prose">{p['body']}</div>
  {tags}
</article>
{nav}"""
        page(p["url"], p["title"], body, active="blog", desc=p["excerpt"], image=p["image"])


def build_feed():
    from email.utils import format_datetime
    from datetime import datetime, timezone
    items = ""
    for p in POSTS[:20]:
        d = format_datetime(datetime.strptime(p["date"], "%Y-%m-%d").replace(tzinfo=timezone.utc))
        items += f"""  <item>
    <title>{e(p['title'])}</title>
    <link>{URL}{p['url']}</link>
    <guid>{URL}{p['url']}</guid>
    <pubDate>{d}</pubDate>
    <description>{e(p['excerpt'])}</description>
  </item>
"""
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
<channel>
  <title>Yannick Dupont — Blog</title>
  <link>{URL}/blog/</link>
  <description>Notes on product, play and learning.</description>
  <language>en</language>
{items}</channel>
</rss>
"""
    open(os.path.join(ROOT, "feed.xml"), "w", encoding="utf-8").write(xml)


def build_flipbooks():
    for slug, f in SITE["flipbooks"].items():
        body = f"""
<section class="wrap page-head"><h1>{e(f['title'])}</h1></section>
<section class="wrap">
  <div class="pdf-embed tall">
    <iframe src="{f['pdf']}#view=FitH" title="{e(f['title'])}"></iframe>
    <a class="btn small" href="{f['pdf']}" target="_blank" rel="noopener">Open the PDF</a>
  </div>
  <p><a class="mono link-arrow" href="/portfolio/">← Back to portfolio</a></p>
</section>"""
        page(f"/flipbook/{slug}/", f["title"], body, active="portfolio")


def build_contact():
    body = f"""
<section class="contact">
  <div class="wrap contact-inner">
    <img src="{G['explore']}" alt="" class="contact-doodle" width="300" height="307">
    <div>
      <p class="mono">Feel free to</p>
      <h1>Contact me!</h1>
      <p class="contact-mail"><a href="mailto:{MAIL}">{MAIL}</a></p>
      <div class="contact-cols">
        <div><h6>Canada</h6><p class="mono">Montreal</p></div>
        <div><h6>Denmark</h6><p class="mono">Billund</p></div>
        <div><h6>Elsewhere</h6><p class="mono"><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a> · <a href="{ETSY}" target="_blank" rel="noopener">Etsy</a></p></div>
      </div>
    </div>
  </div>
</section>"""
    page("/contact-me/", "Contact me", body, active="contact", desc="Get in touch with Yannick Dupont — Montreal, Canada and Billund, Denmark.")


def build_404():
    body = f"""
<section class="wrap page-head notfound">
  <img src="{G['explore']}" alt="" width="240" height="246">
  <h1>Page not found</h1>
  <p class="lead">This page wandered off. Try the <a href="/portfolio/">portfolio</a> or go <a href="/">home</a>.</p>
</section>"""
    page("/404", "Page not found", body)


def build_sitemap():
    paths = ["/", "/portfolio/", "/contact-me/", "/blog/"] + [p["url"] for p in POSTS]
    paths += [f"/portfolio-item/{g['slug']}/" for g in SITE["grid"]]
    paths += [f"/flipbook/{s}/" for s in SITE["flipbooks"]]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    xml += "".join(f"  <url><loc>{URL}{p}</loc></url>\n" for p in paths) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(xml)
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n")


if __name__ == "__main__":
    generated = {"portfolio", "portfolio-item", "flipbook", "contact-me", "blog"}
    generated |= {p["url"].strip("/").split("/")[0] for p in POSTS}
    generated -= {"", "assets", "content", ".git", ".vercel"}  # never wipe source folders
    for d in generated:
        shutil.rmtree(os.path.join(ROOT, d), ignore_errors=True)
    build_home(); build_portfolio(); build_items(); build_blog(); build_feed(); build_flipbooks(); build_contact(); build_404(); build_sitemap()
    print("Built.")
