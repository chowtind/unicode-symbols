<!-- languages -->
**English** | [العربية](README.ar.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Français](README.fr.md) | [हिन्दी](README.hi.md) | [Bahasa Indonesia](README.id.md) | [Italiano](README.it.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [ไทย](README.th.md) | [Türkçe](README.tr.md) | [Українська](README.uk.md) | [Tiếng Việt](README.vi.md) | [简体中文](README.zh-cn.md) | [繁體中文](README.zh-tw.md)
<!-- /languages -->

# Unicode symbols

Tables of the Unicode symbols people copy most often, sorted into 22 categories. Every symbol comes with its official name, code point, HTML entity, CSS escape, JavaScript escape and, where one exists, the Windows Alt code.

GitHub has no copy button for table cells. To copy symbols by clicking them, use [yestoolbox.com/symbols](https://yestoolbox.com/symbols/), the site this list was made for.

To look up a code by symbol or name, use the [searchable table](https://chowtind.github.io/unicode-symbols/).

<!-- index -->

| Category | Symbols | Examples |
|---|---|---|
| [Arrow symbols](tables/arrows.md) | 97 | ← ↑ → ↓ ↔ ↕ ↖ ↗ ↘ ↙ |
| [Star symbols](tables/stars.md) | 44 | ★ ☆ ✦ ✧ ✩ ✪ ✫ ✬ ✭ ✮ ✯ ✰ |
| [Heart symbols](tables/hearts.md) | 33 | ♥ ♡ ❤ ❥ ❣ ❦ ❧ ღ |
| [Check mark symbols](tables/check-marks.md) | 22 | ✓ ✔ ☑ √ ✅ |
| [Math symbols](tables/math.md) | 79 | + − × ÷ ± ∓ = ≠ ≈ ≡ < > |
| [Number symbols](tables/numbers.md) | 104 | ① ② ③ ④ ⑤ ⑥ ⑦ ⑧ ⑨ ⑩ ⑪ ⑫ |
| [Bullet point symbols](tables/bullets.md) | 32 | • ‣ ◦ ⁃ ∙ · ● ○ ◉ ◎ ◌ ◍ |
| [Music symbols](tables/music.md) | 24 | ♩ ♪ ♫ ♬ ♭ ♮ ♯ 𝄞 𝄢 𝄡 𝄪 𝄫 |
| [Currency symbols](tables/currency.md) | 39 | $ € £ ¥ ₩ ₹ ₽ ₺ ₫ ₱ ฿ ₪ |
| [Bracket symbols](tables/brackets.md) | 46 | 「 」 『 』 【 】 《 》 〈 〉 〔 〕 |
| [Greek letters](tables/greek.md) | 55 | Α Β Γ Δ Ε Ζ Η Θ Ι Κ Λ Μ |
| [Quotation marks](tables/quotation-marks.md) | 38 | “ ” „ ‟ " ＂ « » ❝ ❞ 〝 〞 |
| [Punctuation marks](tables/punctuation.md) | 60 | . , : ; ! ? … · ‥ |
| [Triangle symbols](tables/triangles.md) | 48 | ▲ ▼ ◀ ▶ ▴ ▾ ◂ ▸ ◢ ◣ ◤ ◥ |
| [Square symbols](tables/squares.md) | 76 | ■ ▪ ◾ ◼ ⬛ ▮ ▬ ▰ ▖ ▗ ▘ ▝ |
| [Circle symbols](tables/circles.md) | 50 | ● • ∙ ⚫ ⬤ ◉ ◎ ⦿ ⚬ |
| [Line symbols](tables/lines.md) | 75 | ─ ━ — ― ⎯ ﹘ – ‒ ー ＿ _ ‾ |
| [Gender symbols](tables/gender.md) | 29 | ♂ ♀ ⚥ ⚢ ⚣ ⚤ |
| [Zodiac symbols](tables/zodiac.md) | 49 | ♈ ♉ ♊ ♋ ♌ ♍ ♎ ♏ ♐ ♑ ♒ ♓ |
| [Flower symbols](tables/flowers.md) | 42 | ✿ ❀ ❁ ✾ ✽ ❃ ❊ ❋ ✻ ✼ ❉ ⚘ |
| [Cross symbols](tables/crosses.md) | 33 | ✝ ✞ ✟ † ‡ ☦ ☨ ☩ ♰ ♱ |
| [Japanese letters](tables/japanese-letters.md) | 181 | あ い う え お か き く け こ さ し |

<!-- /index -->

## Data files

- [`data/symbols.json`](data/symbols.json): one object per symbol
- [`data/symbols.csv`](data/symbols.csv): the same rows for spreadsheets
- [`data/groups.json`](data/groups.json): the hand-sorted source list

```json
{"symbol": "→", "name": "RIGHTWARDS ARROW", "codepoint": "U+2192", "html": "&rarr;", "css": "\\2192", "js": "\\u2192", "alt": "Alt+26", "category": "arrows", "group": "Basic"}
```

A symbol can appear in more than one category. ▲, for example, is listed under arrows and under triangles.

## Using the codes

- HTML: paste the entity, `&rarr;` or `&#10148;`.
- CSS: `content: "\2192";`. Add a space after the code if a letter or digit follows.
- JavaScript: `"\u2192"`. Code points above U+FFFF use the `\u{1F496}` form.
- Windows: hold Alt and type the number on the numeric keypad with Num Lock on. Codes starting with 0 use the Windows-1252 table, the others use code page 437, so they assume an English (US) system. In Word you can also type the hex code and press Alt+X.
- Mac: press Control+Command+Space and search by name.

Some symbols, such as ❤ and ✔, have a text form and an emoji form. Append U+FE0E to ask for the text form or U+FE0F for the emoji form. The font on the device decides in the end.

## Changing the list

Edit `data/groups.json`, then run `python3 build.py`. It needs Python 3.9 or later and no packages. The translated READMEs and the pages in `docs/` come from `i18n/`, one file per language. Pull requests with missing symbols, new languages or better translations are welcome.

## License

MIT
