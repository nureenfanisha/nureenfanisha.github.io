"""Builds the website from content.json.

Run from the website folder:  python3 content/build.py
Writes index.html and one page per work area. Edit content.json, then rebuild.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
import hashlib
CSS_V = hashlib.md5((ROOT / "style.css").read_bytes()).hexdigest()[:8]  # changes when style.css changes, so browsers reload it
DATA = json.loads((ROOT / "content" / "content.json").read_text(encoding="utf-8"))
P = DATA["person"]
AREAS = {a["id"]: a for a in DATA["areas"]}
ITEMS = DATA["items"]
BY_ID = {i["id"]: i for i in ITEMS}
TYPE_LABEL = {"course": "Relevant courses", "work": "Relevant projects and experiences", "pub": "Publications and reports", "talk": "Speaking and engagement"}
TYPE_SHORT = {"course": "Course", "work": "Project", "pub": "Publication", "talk": "Speaking"}

e = html.escape
HAS_PHOTO = (ROOT / "images" / "profile.jpg").exists()
CV = "cv/Nureen-Anisha-CV.pdf"
HAS_CV = (ROOT / CV).exists()


def page(title, desc, body):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400;6..72,500&family=Source+Sans+3:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v={CSS_V}">
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="index.html">{e(P['name'])}</a>
  <nav><a href="index.html#areas">My work</a><a href="index.html#contact">Contact</a></nav>
</div></header>
{body}
<footer id="contact"><div class="wrap">
  <h2>Get in touch</h2>
  <p class="avail">{e(P['availability'])}</p>
  <ul class="contact-list">
    <li><span>Email</span><a href="mailto:{e(P['email'])}">{e(P['email'])}</a></li>
    <li><span>Phone</span><a href="tel:+1{e(P['phone'].replace('-', ''))}">{e(P['phone'])}</a></li>
    <li><span>LinkedIn</span><a href="{e(P['linkedin'])}">linkedin.com/in/nureen-faiza-anisha</a></li>
    <li><span>Scholar</span><a href="{e(P['scholar'])}">Google Scholar profile</a></li>
  </ul>
  <p class="fine">© {e(P['name'])}</p>
</div></footer>
</body>
</html>
"""


def year_key(item):
    """Newest first: sort by end year ('present' counts as latest), then start year."""
    parts = item["years"].replace("–", "-").split("-")
    start = int(parts[0][:4])
    end = 9999 if "present" in parts[-1] else int(parts[-1][:4])
    return (end, start)


def area_tags(item, skip=None):
    return "".join(
        f'<a class="tag" href="{AREAS[a]["slug"]}.html">{e(AREAS[a]["name"])}</a>'
        for a in item["areas"] if a != skip)


def item_html(item, skip_area=None, show_type=False):
    title = e(item["title"])
    if item.get("link"):
        title = f'<a href="{e(item["link"])}">{title} ↗</a>'
    kind = f'<span class="kind">{TYPE_SHORT[item["type"]]}</span>' if show_type else ""
    desc = f'<p class="desc">{e(item["desc"])}</p>' if item.get("desc") else ""
    if item.get("bullets"):
        desc = '<ul class="points">' + "".join(f"<li>{e(b)}</li>" for b in item["bullets"]) + "</ul>"
    return f"""<li class="item">
  <div class="when">{e(item['years'])}</div>
  <div>
    {kind}<h3>{title}</h3>
    <p class="org">{e(item['org'])}</p>
    {desc}
    <div class="tags">{area_tags(item, skip_area)}</div>
  </div>
</li>"""


def portrait():
    if HAS_PHOTO:
        return f'<img class="portrait" src="images/profile.jpg" alt="Portrait of {e(P["name"])}">'
    initials = "".join(w[0] for w in P["name"].split()[::2])
    return f'<div class="portrait placeholder" aria-hidden="true">{initials}</div>'


def id_block():
    aff = "".join(f"<span>{e(x)}</span>" for x in P.get("affiliation", []))
    li = P["linkedin"].rstrip("/").split("linkedin.com/")[-1]
    return (f'<div class="id"><b>{e(P["name"])}</b>'
            + "".join(f'<span class="role">{e(x)}</span>' for x in P.get("role", []))
            + f'<p class="aff">{aff}</p>'
            f'<p class="links"><a href="mailto:{e(P["email"])}">{e(P["email"])}</a>'
            f'<a href="tel:+1{e(P["phone"].replace("-", ""))}">{e(P["phone"])}</a>'
            f'<a href="{e(P["linkedin"])}">LinkedIn</a>'
            f'<a href="{e(P["scholar"])}">Google Scholar</a></p></div>')


def area_cards(exclude=None):
    out = []
    for a in DATA["areas"]:
        if a["id"] == exclude:
            continue
        n = sum(a["id"] in i["areas"] for i in ITEMS)
        out.append(f"""<a class="card" href="{a['slug']}.html">
  <h3>{e(a['name'])}</h3>
  <p>{e(a['short'])}</p>
  <span class="more">{n} projects, publications, and experiences →</span>
</a>""")
    return "\n".join(out)


def build_home():
    stats = "".join(f'<div class="stat"><b>{e(n)}</b><span>{e(t)}</span></div>' for n, t in DATA["stats"])
    caps = "".join(f'<details class="cap"><summary><h3>{e(t)}</h3></summary>' + "".join(f"<p>{e(y)}</p>" for y in x.split(chr(10)+chr(10))) + '</details>' for t, x in DATA["capabilities"])
    hl = "".join(
        f'<li><span class="kind">{TYPE_SHORT[BY_ID[i]["type"]]} · {e(BY_ID[i]["years"])}</span>'
        + (f'<a href="{e(BY_ID[i]["link"])}">{e(BY_ID[i]["title"])} ↗</a>' if BY_ID[i].get("link") else e(BY_ID[i]["title"]))
        + "</li>" for i in DATA["highlights"])
    pc = DATA.get("profile_card")
    profile = (f'<a class="pcard" href="{e(pc["url"])}"><img src="{e(pc["image"])}" alt="" loading="lazy">'
               f'<span class="pc-site">{e(pc["site"])}</span><b>{e(pc["title"])}</b>'
               f'<span class="pc-x">{e(pc["excerpt"])}</span><span class="more">Read the profile ↗</span></a>') if pc else ""
    photos = "".join(f'<figure><img src="{e(src)}" alt="{e(alt)}" loading="lazy"><figcaption>{e(cap)}</figcaption></figure>'
                     for src, alt, cap in DATA.get("field_photos", []))
    awards = "".join(f'<li><span>{e(a)}</span><span class="yr">{e(y)}</span></li>' for a, y in DATA["awards"])
    cv_btn = f'<a class="btn" href="{CV}">Download CV</a>' if HAS_CV else ""
    body = f"""<main>
<section class="hero"><div class="wrap hero-grid">
  <div class="id-card">
    {portrait()}
    {id_block()}
  </div>
  <div>
    <p class="open"><a href="#contact">{e(P['open_badge'])}</a></p>
    <h1 class="sr-only">{e(P['name'])}</h1>
    {"".join(f'<p class="lead">{e(x)}</p>' for x in P['summary'].split(chr(10)+chr(10)))}
    <p class="actions"><a class="btn primary" href="#areas">Explore my work</a><a class="btn" href="{e(P['linkedin'])}">LinkedIn</a></p>
  </div>
</div></section>

<section class="band"><div class="wrap stats">{stats}</div></section>

<section><div class="wrap">
  <h2>What I bring</h2>
  <p class="intro">Click a heading to read more.</p>
  <div class="caps">{caps}</div>
</div></section>

<section class="alt" id="areas"><div class="wrap">
  <h2>Explore my work by area</h2>
  <p class="intro">Click an area to see the projects, publications, and experiences behind it.</p>
  <div class="areas-layout">
    <div class="cards">{area_cards()}</div>
    <aside class="side">
      {'<h3>Featured profile</h3>' + profile if profile else ''}
      <h3>Highlights</h3>
      <ul class="hl">{hl}</ul>
      <h3>Snapshots</h3>
      <div class="photos">{photos}</div>
    </aside>
  </div>
</div></section>

<section class="awards-sec"><div class="wrap">
  <details>
    <summary>Awards, fellowships, and service</summary>
    <ul class="awards">{awards}</ul>
  </details>
</div></section>
</main>"""
    (ROOT / "index.html").write_text(
        page(f"{P['name']}: {P['title']}", P["summary"].replace(chr(10)+chr(10), " "), body), encoding="utf-8")


def build_area(a):
    mine = [i for i in ITEMS if a["id"] in i["areas"]]
    sections = []
    order = ("course", "work", "pub", "talk") if a["id"] == "academic" else ("work", "course", "pub", "talk")
    for t in order:
        rows = sorted((i for i in mine if i["type"] == t), key=year_key, reverse=True)
        pin = a.get("pin_first", [])
        rows.sort(key=lambda i: pin.index(i["id"]) if i["id"] in pin else len(pin))
        if rows:
            sections.append(f'<h2>{a.get("labels", {}).get(t, TYPE_LABEL[t])} <span class="count">{len(rows)}</span></h2>'
                            f'<ul class="items">{"".join(item_html(i, a["id"]) for i in rows)}</ul>')
    topics = "".join(f"<li>{e(t)}</li>" for t in a["topics"])
    photo = (f'<figure class="area-photo{" tall" if a.get("photo_tall") else ""}"><img src="{e(a["photo"])}" alt="{e(a.get("photo_alt", ""))}">'
             + (f'<figcaption>{e(a["caption"])}</figcaption>' if a.get("caption") else "") + '</figure>') if a.get("photo") else ""
    body = f"""<main>
<section class="area-head"><div class="wrap">
  <a class="back" href="index.html#areas">← All areas</a>
  <div class="{'area-grid' if photo else ''}">
  <div>
  <h1>{e(a['name'])}</h1>
  {"".join(f'<p class="lead">{e(x)}</p>' for x in a['summary'].split(chr(10)+chr(10)))}
  </div>
  {photo}
  </div>
  {f'<p class="cv-cta"><a class="btn primary big" href="{e(a["cv"])}" download>Download my CV: {e(a["name"])} focus (PDF)</a></p>' if (ROOT / a.get("cv", "-")).exists() else ""}
  <h2 class="label">Expertise</h2>
  <ul class="topics">{topics}</ul>
</div></section>
<section><div class="wrap">
  {''.join(sections)}
  <p class="note">Tags under each entry show the other areas it connects to.</p>
</div></section>
<section class="alt"><div class="wrap">
  <h2>Other areas of my work</h2>
  <div class="cards">{area_cards(exclude=a['id'])}</div>
</div></section>
</main>"""
    (ROOT / f"{a['slug']}.html").write_text(
        page(f"{a['name']}: {P['name']}", a["short"], body), encoding="utf-8")


if __name__ == "__main__":
    build_home()
    for a in DATA["areas"]:
        build_area(a)
    print("built", 1 + len(DATA["areas"]), "pages")
