#!/usr/bin/env python3
"""Builds data/symbols.json, data/symbols.csv, tables/*.md and the index in README.md from data/groups.json."""
import csv
import json
import re
import unicodedata
from html.entities import codepoint2name
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://yestoolbox.com/symbols/"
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


def main():
    categories = json.loads((ROOT / "data/groups.json").read_text("utf-8"))
    rows, index = [], []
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
    readme.write_text(text, "utf-8")
    print(len(categories), "categories,", len(rows), "rows,", len({r["symbol"] for r in rows}), "different symbols")


if __name__ == "__main__":
    main()
