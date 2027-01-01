#!/usr/bin/env python3
"""Builds the data files, tables/*.md and every README from data/groups.json and i18n/*.json."""
import csv
import json
import re
import unicodedata
from html.entities import codepoint2name
from pathlib import Path

import pages

ROOT = Path(__file__).parent
HOME = "https://yestoolbox.com/"
SITE = HOME + "symbols/"
INVISIBLE = {"Cc", "Cf", "Zs"}

# Code page 437 draws these for the control range, which is why Alt+1 types a smiley
CP437_LOW = dict(zip("☺☻♥♦♣♠•◘○◙♂♀♪♫☼►◄↕‼¶§▬↨↑↓→←∟↔▲▼", range(1, 32)))


def alt_code(ch):
    if ch in CP437_LOW:
        return f"Alt+{CP437_LOW[ch]}"
    if ord(ch) < 128:
        return ""
    for page, prefix in (("cp437", ""), ("cp1252", "0")):
        try:
            return f"Alt+{prefix}{ch.encode(page)[0]}"
        except UnicodeEncodeError:
            pass
    return ""


def describe(seq, category, group):
    points = [ord(c) for c in seq]
    names = [unicodedata.name(c, "") for c in seq if c != "\ufe0f"]
    named = codepoint2name.get(points[0]) if len(points) == 1 else None
    return {
        "symbol": seq,
        "name": " + ".join(names),
        "codepoint": " ".join(f"U+{p:04X}" for p in points),
        "html": f"&{named};" if named else "".join(f"&#{p};" for p in points),
        "css": "".join(f"\\{p:X}" if i == len(points) - 1 else f"\\{p:X} " for i, p in enumerate(points)),
        "js": "".join(f"\\u{p:04X}" if p < 0x10000 else f"\\u{{{p:X}}}" for p in points),
        "alt": alt_code(seq) if len(seq) == 1 else "",
        "category": category,
        "group": group,
    }


def cell(row):
    if len(row["symbol"]) == 1 and unicodedata.category(row["symbol"]) in INVISIBLE:
        return "(invisible)"
    return {"|": "\\|", "`": "\\`", "*": "\\*", "_": "\\_", "~": "\\~", "<": "&lt;"}.get(row["symbol"], row["symbol"])


def switcher(translations, current):
    """Links to the other READMEs, the current one in bold."""
    links = {"en": ("English", "README.md")} | {k: (v["language"], f"README.{k}.md") for k, v in translations.items()}
    return " | ".join(f"**{name}**" if k == current else f"[{name}]({href})" for k, (name, href) in links.items())


def localized(lang, t, stats, translations):
    site = f"{HOME}{lang}/symbols/"
    code = {"html": "`&rarr;`", "css": '`content: "\\2192";`', "js": '`"\\u2192"`'}
    out = [switcher(translations, lang), "", f"# {t['title']}", "", t["intro"], "", t["click"].replace("{site}", f"[yestoolbox.com]({site})"), "", f"[{t['page']['heading']}]({pages.PAGES}{lang}/)", ""]
    out += ["| " + " | ".join(t["columns"]) + " |", "|---|---|---|---|"]
    for cid, count, examples in stats:
        out.append(f"| [{t['categories'][cid]}](tables/{cid}.md) | {count} | {examples} | [{t['open']}]({site}{cid}/) |")
    out += ["", t["names"], "", f"## {t['data']}", ""]
    out += [f"- [`data/{name}`](data/{name}): {text}" for name, text in zip(("symbols.json", "symbols.csv", "groups.json"), t["files"])]
    out += ["", f"## {t['codes']}", ""]
    out += ["- " + re.sub(r"\{(\w+)\}", lambda m: code[m[1]], t[k]) for k in ("html", "css", "js", "windows", "mac")]
    out += ["", f"## {t['license']}", "", "MIT", ""]
    (ROOT / f"README.{lang}.md").write_text("\n".join(out), "utf-8")


def main():
    categories = json.loads((ROOT / "data/groups.json").read_text("utf-8"))
    translations = {f.stem: json.loads(f.read_text("utf-8")) for f in sorted((ROOT / "i18n").glob("*.json"))}
    rows, index, stats = [], [], []
    for cat in categories:
        page = [f"# {cat['name']}", "", f"[Back to the index](../README.md) | [Click-to-copy version]({SITE}{cat['id']}/)", ""]
        count = 0
        for group in cat["groups"]:
            items = [describe(s, cat["id"], group["name"]) for s in re.split(" ", group["symbols"]) if s]
            rows += items
            count += len(items)
            page += [f"## {group['name']}", "", "| | Name | Code point | HTML | CSS | JavaScript | Windows |", "|---|---|---|---|---|---|---|"]
            page += [f"| {cell(r)} | {r['name']} | {r['codepoint']} | `{r['html']}` | `{r['css']}` | `{r['js']}` | {r['alt']} |" for r in items]
            page.append("")
        (ROOT / f"tables/{cat['id']}.md").write_text("\n".join(page), "utf-8")
        visible = [s for s in cat["groups"][0]["symbols"].split() if s][:12]
        stats.append((cat["id"], count, " ".join(visible)))
        index.append(f"| [{cat['name']}](tables/{cat['id']}.md) | {count} | {' '.join(visible)} |")

    (ROOT / "data/symbols.json").write_text(
        "[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n", "utf-8")
    with open(ROOT / "data/symbols.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    readme = ROOT / "README.md"
    table = "\n".join(["| Category | Symbols | Examples |", "|---|---|---|", *index])
    text = re.sub(r"(<!-- index -->\n).*?(<!-- /index -->)", lambda m: m[1] + "\n" + table + "\n\n" + m[2], readme.read_text("utf-8"), flags=re.S)
    text = re.sub(r"(<!-- languages -->\n).*?(\n<!-- /languages -->)", lambda m: m[1] + switcher(translations, "en") + m[2], text, flags=re.S)
    readme.write_text(text, "utf-8")
    for lang, t in translations.items():
        localized(lang, t, stats, translations)
    print(len(categories), "categories,", len(rows), "rows,", len({r["symbol"] for r in rows}), "different symbols,", len(translations) + 1, "languages")

    pages.main()


if __name__ == "__main__":
    main()
