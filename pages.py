#!/usr/bin/env python3
"""Builds the GitHub Pages site in docs/ from data/symbols.json and i18n/*.json. build.py runs it."""
import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).parent
DOCS = ROOT / "docs"
PAGES = "https://chowtind.github.io/unicode-symbols/"
REPO = "https://github.com/chowtind/unicode-symbols"
COPY_SITE = "https://yestoolbox.com/"
RTL = {"ar"}
TAG = {"zh-tw": "zh-Hant", "zh-cn": "zh-Hans"}

ENGLISH = {
    "language": "English",
    "names": "Names are the official Unicode names.",
    "codes": "Using the codes",
    "html": "HTML: paste the entity, for example {html}.",
    "css": "CSS: {css}. Add a space after the code if a letter or digit follows.",
    "js": "JavaScript: {js}.",
    "windows": "Windows: turn on Num Lock, hold Alt and type the number on the numeric keypad. Codes starting with 0 use Windows-1252, the others use code page 437, so they assume an English (US) system.",
    "mac": "Mac: press Control + Command + Space and search by name.",
    "page": {"heading": "Unicode symbol codes", "search": "Search by symbol, name or code", "copied": "Copied", "none": "No symbols match", "symbol": "Symbol", "name": "Name", "codepoint": "Code point", "download": "Download the JSON and CSV on GitHub", "all": "All", "intro": "Paste a symbol to see what it is, or type a name to find its code. Each row has the official Unicode name, code point, HTML entity, CSS and JavaScript escapes and, where one exists, the Windows Alt code.", "note": "This list comes from {site}, where you can also copy emoji and kaomoji."},
}
SAMPLE = {"html": "<code>&amp;rarr;</code>", "css": '<code>content: "\\2192";</code>', "js": '<code>"\\u2192"</code>'}


def page(lang, t, langs, categories):
    e, ui, root = html.escape, t["page"], "" if lang == "en" else "../"
    url = PAGES if lang == "en" else f"{PAGES}{lang}/"
    site = COPY_SITE + ("" if lang == "en" else lang + "/") + "symbols/"
    note = e(ui["note"]).replace("{site}", f'<a href="{site}">yestoolbox.com</a>')
    alternates = "".join(f'<link rel="alternate" hreflang="{TAG.get(k, k)}" href="{PAGES}{"" if k == "en" else k + "/"}">\n' for k in langs)
    menu = "".join(f'<li><a href="{root or "./"}{"" if k == "en" else k + "/"}" lang="{TAG.get(k, k)}"{" aria-current=page" if k == lang else ""}>{e(v["language"])}</a></li>' for k, v in langs.items())
    options = f'<option value="">{e(ui["all"])}</option>' + "".join(f'<option value="{k}">{e(v)}</option>' for k, v in categories.items())
    tips = "".join("<li>" + re.sub(r"\{(\w+)\}", lambda m: SAMPLE[m[1]], e(t[k])) + "</li>" for k in ("html", "css", "js", "windows", "mac"))
    heads = "".join(f"<th scope=col>{e(h)}</th>" for h in (ui["symbol"], ui["name"], ui["codepoint"], "HTML", "CSS", "JavaScript", "Windows"))
    return f"""<!doctype html>
<html lang="{TAG.get(lang, lang)}"{' dir="rtl"' if lang in RTL else ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(ui["heading"])}: HTML, CSS, JavaScript, Alt</title>
<meta name="description" content="{e(ui["intro"])}">
<link rel="canonical" href="{url}">
{alternates}<link rel="alternate" hreflang="x-default" href="{PAGES}">
<link rel="icon" href="data:,">
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<main>
<h1>{e(ui["heading"])}</h1>
<p>{e(ui["intro"])}</p>
<p>{note}</p>
<form id="filter" role="search">
<input type="search" id="q" placeholder="{e(ui["search"])}" aria-label="{e(ui["search"])}" autocomplete="off">
<select id="c" aria-label="{e(ui["all"])}">{options}</select>
<output id="n"></output>
</form>
<div class="wrap"><table><thead><tr>{heads}</tr></thead><tbody id="rows"></tbody></table></div>
<p id="none" hidden>{e(ui["none"])}</p>
<h2>{e(t["codes"])}</h2>
<ul>{tips}</ul>
<p>{e(t["names"])} <a href="{REPO}">{e(ui["download"])}</a></p>
</main>
<footer><ul>{menu}</ul></footer>
<div id="toast" role="status" data-text="{e(ui["copied"])}"></div>
<script src="{root}app.js" data-json="{root}symbols.json"></script>
</body>
</html>
"""


def main():
    groups = json.loads((ROOT / "data/groups.json").read_text("utf-8"))
    langs = {"en": ENGLISH | {"categories": {g["id"]: g["name"] for g in groups}}}
    langs |= {f.stem: json.loads(f.read_text("utf-8")) for f in sorted((ROOT / "i18n").glob("*.json"))}
    DOCS.mkdir(exist_ok=True)
    # Compact rows: symbol, name, code point, HTML, CSS, JS, Alt, categories. One row per symbol
    rows = {}
    for r in json.loads((ROOT / "data/symbols.json").read_text("utf-8")):
        row = rows.setdefault(r["symbol"], [r["symbol"], r["name"], r["codepoint"], r["html"], r["css"], r["js"], r["alt"], []])
        row[7].append(r["category"])
    (DOCS / "symbols.json").write_text(json.dumps(list(rows.values()), ensure_ascii=False, separators=(",", ":")), "utf-8")
    for name in ("style.css", "app.js"):
        shutil.copy(ROOT / "web" / name, DOCS / name)
    (DOCS / ".nojekyll").touch()
    for lang, t in langs.items():
        out = DOCS if lang == "en" else DOCS / lang
        out.mkdir(exist_ok=True)
        (out / "index.html").write_text(page(lang, t, langs, t["categories"]), "utf-8")
    urls = "".join(f"<url><loc>{PAGES}{'' if k == 'en' else k + '/'}</loc></url>\n" for k in langs)
    (DOCS / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', "utf-8")
    print(len(langs), "pages,", len(rows), "symbols")


if __name__ == "__main__":
    main()
