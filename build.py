#!/usr/bin/env python3
"""Build the static site into ./site

  content/notes/*.tex   LaTeX notes   -> content/notes/markdown/*.md -> site/notes/<slug>.html
  content/notes/*.md    Markdown notes (used as-is)                -> site/notes/<slug>.html
  content/reviews/*.md  Book reviews                               -> site/reviews/<slug>.html
  content/novel/*.md    Novel chapters (Project 1)                 -> site/novel/<slug>.html
  content/music/*       Audio (mp3/ogg/m4a/wav/flac)               -> site/music/audio/
  content/site.json     Home text, section text, track titles

Files are ordered by name, so prefix them: 01-..., 02-...
KaTeX and the Alegreya font are bundled in assets/, so the site has no outside dependencies.
Needs pandoc (https://pandoc.org/installing.html). Run: python3 build.py
"""
import html, json, re, shutil, subprocess, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONTENT, OUT = ROOT / "content", ROOT / "site"
CFG = json.loads((CONTENT / "site.json").read_text(encoding="utf-8"))
SECTIONS = ["notes", "music", "reviews", "novel"]  # order on the home page
AUDIO_EXT = {".mp3", ".ogg", ".m4a", ".wav", ".flac", ".opus"}
esc = html.escape

ICON = {
    "back": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5"/><path d="m12 19-7-7 7-7"/></svg>',
    "home": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V20a1 1 0 0 0 1 1h4v-6h4v6h4a1 1 0 0 0 1-1V9.5"/></svg>',
    "list": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h10"/></svg>',
    "toc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M3 6h12M3 12h12M3 18h12M19 6h2M19 12h2M19 18h2"/></svg>',
    "prev": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></svg>',
    "next": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>',
    "x": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></svg>',
}


def pandoc(args, text=None):
    r = subprocess.run(["pandoc", *args], input=text, capture_output=True, text=True, cwd=ROOT)
    if r.returncode:
        raise SystemExit(f"pandoc {' '.join(args)} failed:\n{r.stderr}")
    return r.stdout


def meta(md_path):
    """Read title/author/date/badge from a markdown file's YAML header via pandoc."""
    with tempfile.NamedTemporaryFile("w", suffix=".tpl", delete=False) as t:
        t.write("$title$\x1f$author$\x1f$date$\x1f$badge$\n")
    vals = pandoc([str(md_path), "-f", "markdown", "-t", "plain", "--template", t.name]).strip().split("\x1f")
    Path(t.name).unlink()
    vals += [""] * (4 - len(vals))
    return dict(zip(["title", "author", "date", "badge"], [v.strip() for v in vals]))


def demote(body):
    """h1 -> h2 etc., since the page title is the only h1."""
    return re.sub(r"<(/?)h([1-5])\b", lambda m: f"<{m[1]}h{int(m[2]) + 1}", body)


def slug_of(p):
    return re.sub(r"^\d+[-_ ]*", "", p.stem) or p.stem


def head(title, depth, math=False):
    up = "../" * depth
    k = (f'<link rel="stylesheet" href="{up}assets/katex/katex.min.css">\n<script defer src="{up}assets/katex/katex.min.js"></script>\n'
         if math else "")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<link rel="preload" href="{up}assets/fonts/alegreya-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
{k}<link rel="stylesheet" href="{up}assets/style.css">
<script defer src="{up}assets/site.js"></script>
</head>
"""


def card(href, label, title, badge, attrs=""):
    tag, h = ("button", "") if attrs else ("a", f' href="{esc(href)}"')
    b = f'<span class="badge"{" data-dur" if badge == "" and attrs else ""}>{esc(badge)}</span>' if (badge or attrs) else ""
    return (f'<{tag} class="card"{h}{attrs}><span class="label">{esc(label)}</span>'
            f'<span class="title">{esc(title)}</span>{b}</{tag}>')


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


# ---------------------------------------------------------------- collect
def collect_notes():
    src, mddir = CONTENT / "notes", CONTENT / "notes" / "markdown"
    mddir.mkdir(parents=True, exist_ok=True)
    items = []
    for p in sorted(src.glob("*")):
        if p.suffix == ".tex":
            md = mddir / f"{p.stem}.md"
            pandoc([str(p), "-f", "latex", "-t", "markdown", "-s", "--wrap=none", "-o", str(md)])
            badge = re.search(r"^%\s*badge:\s*(.+)$", p.read_text(encoding="utf-8"), re.M)
            m = meta(md)
            if badge and not m["badge"]:
                m["badge"] = badge.group(1).strip()
        elif p.suffix == ".md":
            md, m = p, meta(p)
        else:
            continue
        body = demote(pandoc([str(md), "-f", "markdown", "-t", "html5", "--katex", "--number-sections"]))
        items.append(dict(m, slug=slug_of(p), body=body, title=m["title"] or slug_of(p).replace("-", " ").title()))
    return items


def collect_reviews():
    items = []
    for p in sorted((CONTENT / "reviews").glob("*.md")):
        m = meta(p)
        body = demote(pandoc([str(p), "-f", "markdown", "-t", "html5", "--katex"]))
        items.append(dict(m, slug=slug_of(p), body=body, title=m["title"] or slug_of(p).replace("-", " ").title(),
                          badge=m["badge"] or m["author"]))
    return items


def collect_novel():
    items = []
    for p in sorted((CONTENT / "novel").glob("*")):
        if p.suffix not in (".md", ".tex"):
            continue
        fmt = "latex" if p.suffix == ".tex" else "markdown"
        m = meta(p) if fmt == "markdown" else {"title": "", "author": "", "date": "", "badge": ""}
        body = demote(pandoc([str(p), "-f", fmt, "-t", "html5", "--katex"]))
        items.append(dict(m, slug=slug_of(p), body=body, title=m["title"] or slug_of(p).replace("-", " ").title(),
                          author="", date=""))
    return items


def collect_music():
    info = CFG.get("music", {})
    items = []
    for p in sorted((CONTENT / "music").glob("*")):
        if p.suffix.lower() in AUDIO_EXT:
            i = info.get(p.name, {})
            items.append(dict(file=p, title=i.get("title") or slug_of(p).replace("-", " ").title(), badge=i.get("badge", "")))
    return items


# ---------------------------------------------------------------- pages
def side(title, subtitle, about_html, extra="", back=None):
    b = f'<a class="btn btn-circle back" href="{back}" aria-label="Back">{ICON["back"]}</a>' if back else ""
    sub = f"\n  <h2>{esc(subtitle)}</h2>" if subtitle else ""
    return f"""{b}<aside class="side">
  <h1>{esc(title)}</h1>{sub}
  <div class="about">{about_html}</div>{extra}
</aside>"""


def home(counts):
    secs = CFG["sections"]
    intro = "".join(f"<p>{esc(p)}</p>" for p in CFG["intro"])
    tags = ('<div class="tags">' + "".join(f'<span class="badge">{esc(t)}</span>' for t in CFG["interests"]) + "</div>"
            if CFG.get("interests") else "")
    unit = {"notes": ("note", "notes"), "music": ("track", "tracks"), "reviews": ("review", "reviews"),
            "novel": ("chapter", "chapters")}
    cards = []
    for i, key in enumerate(SECTIONS, 1):
        n = counts[key]
        cards.append(card(f"{key}/index.html", f"Section {i}", secs[key]["title"], f"{n} {unit[key][n != 1]}"))
    write(OUT / "index.html", head(CFG["name"], 0) + f"""<body>
<div class="layout">
{side(CFG["name"], CFG["tagline"], intro, tags)}
<nav class="list">
{chr(10).join(cards)}
</nav>
</div>
</body>
</html>
""")


def section_index(key, items, cards_html, extra_body=""):
    s = CFG["sections"][key]
    empty = '<p class="empty">Nothing here yet.</p>' if not items else ""
    write(OUT / key / "index.html", head(f'{s["title"]} — {CFG["name"]}', 1) + f"""<body>
<div class="layout">
{side(s["title"], s["subtitle"], f'<p>{esc(s["about"])}</p>', back="../index.html")}
<nav class="list">
{cards_html}{empty}
</nav>
</div>
{extra_body}</body>
</html>
""")


def reader(key, items, i):
    s, it = CFG["sections"][key], items[i]
    label = s["label"]
    toc = "\n".join(
        f'<a class="btn btn-ghost{" current" if j == i else ""}" href="{esc(x["slug"])}.html"><span class="n">{j + 1}</span>{esc(x["title"])}</a>'
        for j, x in enumerate(items))
    prev = (f'<a class="btn btn-soft" href="{esc(items[i-1]["slug"])}.html">{ICON["prev"]}<span>Previous</span></a>' if i > 0
            else f'<a class="btn btn-soft" href="index.html">{ICON["list"]}<span>{esc(s["title"])}</span></a>')
    nxt = (f'<a class="btn btn-soft" href="{esc(items[i+1]["slug"])}.html"><span>Next</span>{ICON["next"]}</a>' if i + 1 < len(items)
           else f'<a class="btn btn-soft" href="../index.html"><span>Home</span>{ICON["home"]}</a>')
    heading = f'{label} {i + 1}: {it["title"]}' if key == "novel" else it["title"]
    by = it.get("author") and f'By: {it["author"]}' or it.get("date") or ""
    byline = f'<p class="byline">{esc(by)}</p>' if by else ""
    write(OUT / key / f'{it["slug"]}.html', head(f'{it["title"]} — {CFG["name"]}', 1, math=True) + f"""<body>
<nav class="topnav">
  <a class="btn btn-ghost btn-square" href="../index.html" aria-label="Home">{ICON["home"]}</a>
  <button class="btn btn-outline" data-open-contents>{ICON["toc"]}Contents</button>
  <a class="btn btn-ghost btn-square" href="index.html" aria-label="{esc(s["title"])}">{ICON["list"]}</a>
</nav>
<dialog class="contents">
  <button class="btn btn-ghost btn-circle close" style="width:32px;height:32px" aria-label="Close">{ICON["x"]}</button>
  <h3>{esc(s["title"])}</h3>
  {toc}
</dialog>
<main class="reader">
<article class="prose">
<header><h1>{esc(heading)}</h1>{byline}</header>
{it["body"]}
</article>
<div class="pager">{prev}<span class="pos">{esc(label)} {i + 1}</span>{nxt}</div>
</main>
</body>
</html>
""")


PLAYER = """<div class="player">
  <button class="pp" aria-label="Play or pause"></button>
  <div class="meta">
    <div class="now"></div>
    <div class="row"><span class="time cur">0:00</span><input type="range" min="0" max="100" step="0.1" value="0" aria-label="Seek"><span class="time dur">0:00</span></div>
  </div>
</div>
"""


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "assets", OUT / "assets")
    (OUT / ".nojekyll").touch()

    notes, reviews, music, novel = collect_notes(), collect_reviews(), collect_music(), collect_novel()

    for key, items in (("notes", notes), ("reviews", reviews), ("novel", novel)):
        label = CFG["sections"][key]["label"]
        section_index(key, items, "\n".join(
            card(f'{x["slug"]}.html', f"{label} {n}", x["title"], x.get("badge", "")) for n, x in enumerate(items, 1)))
        for i in range(len(items)):
            reader(key, items, i)

    audio_dir = OUT / "music" / "audio"
    audio_dir.mkdir(parents=True, exist_ok=True)
    tcards = []
    for n, t in enumerate(music, 1):
        shutil.copy2(t["file"], audio_dir / t["file"].name)
        tcards.append(card("", f'{CFG["sections"]["music"]["label"]} {n}', t["title"], t["badge"],
                           attrs=f' data-src="audio/{esc(t["file"].name)}"'))
    section_index("music", music, "\n".join(tcards), PLAYER)

    home({"notes": len(notes), "music": len(music), "reviews": len(reviews), "novel": len(novel)})
    print(f"Built site/: {len(notes)} notes, {len(music)} tracks, {len(reviews)} reviews, {len(novel)} chapters")


if __name__ == "__main__":
    main()
