<div align="center">

# ZhongWeiYuanFang

**An open-source multilingual font maintained by DOORS Chinese Wiki**

**English** | [简体中文](README_zh-CN.md)

[![License](https://img.shields.io/badge/License-SIL%20OFL%201.1-B96C00?style=flat-square)](OFL.txt)
[![Characters](https://img.shields.io/badge/Unicode-44%2C935%20chars-2F1B15?style=flat-square)](#language-coverage)
[![Languages](https://img.shields.io/badge/Languages-SC%20%7C%20TC%20%7C%20JP%20%7C%20KO%20%7C%20PL-5C3A21?style=flat-square)](#language-coverage)

[Download](#download--install) · [Language Coverage](#language-coverage) · [Build from Source](#build-from-source) · [License & Credits](#license--credits)

<br>

<img src="assets/specimen.png" alt="ZhongWeiYuanFang multilingual font specimen" width="100%" />

</div>

<br>

## Overview

**ZhongWeiYuanFang（中维圆方）** is an open-source multilingual font maintained by [DOORS Chinese Wiki](https://github.com/DOORS-Chinese-Wiki). It supports Chinese, Japanese, and Korean, along with Latin letters, Polish diacritics, symbols, and custom emojis from **DARKOVARD**'s `DOORS (Revamped)`. It can be used for wikis, subtitles, posters, game mods, and personal or commercial design projects.

## Language Coverage

Covers **44,951** Unicode characters (plus OpenType ligatures), with the following language and symbol coverage:

| Language / Script | Status | Coverage |
| :--- | :---: | :--- |
| **SC (Simplified Chinese)** | ✅ | Unified ideographs (20,992) + Ext-A (6,592) + Ext-B+ (2,369) + Chinese punctuation |
| **TC (Traditional Chinese)** | ✅ | Common and extended Big5 Traditional Chinese characters |
| **JP (Japanese)** | ✅ | Hiragana, Katakana, and common Japanese Kanji |
| **KO (Korean · 한국어)** | ✅ | All 11,172 modern Hangul syllables (`U+AC00`–`U+D7A3`), including the 2,350 syllables in KS X 1001 |
| **PL (Polish)** | ✅ | Full Polish diacritics (`Ą/ą`, `Ć/ć`, `Ę/ę`, `Ł/ł`, `Ń/ń`, `Ó/ó`, `Ś/ś`, `Ź/ź`, `Ż/ż`) styled to match the DOORS Latin glyphs |
| **Latin & Emoji** | ✅ | Latin letters, digits, symbols, 65 custom DOORS emojis (`🚪` `👁` `💀` `🔦` `🔒` `🛗` `🪙` `🪷`, etc.), plus DOORS Wiki icons (`🇨🇳` for Chinese Wiki via OpenType ligature, `🔤` for English Wiki) |

## Download & Install

Download the latest release from [GitHub Releases](https://github.com/doorswiki/font/releases/latest) or grab any format directly from [`fonts/`](fonts/):

- **[`ZhongWeiYuanFang-Regular.ttf`](fonts/ZhongWeiYuanFang-Regular.ttf)** — Widest compatibility; recommended for Windows, Office, video editors, and game engines
- **[`ZhongWeiYuanFang-Regular.otf`](fonts/ZhongWeiYuanFang-Regular.otf)** — Smaller file size; works well in Adobe, Affinity, and desktop publishing tools
- **[`ZhongWeiYuanFang-Regular.woff2`](fonts/ZhongWeiYuanFang-Regular.woff2)** — Web-optimized WOFF2; smallest file size for websites and web apps
- **ZhongWeiYuanFang Mono** — [TTF](fonts/ZhongWeiYuanFangMono-Regular.ttf) · [OTF](fonts/ZhongWeiYuanFangMono-Regular.otf) · [WOFF2](fonts/ZhongWeiYuanFangMono-Regular.woff2)

Both families include [18 icons](src/icons/mapping.json). Mono uses one cell for ASCII and two for Han characters and icons. Kerning and ligatures are disabled in Mono to preserve alignment.

> [!TIP]
> Install either `.ttf` or `.otf`—not both—to avoid duplicate font name conflicts. Once installed, look for **ZhongWeiYuanFang** (or **中维圆方**) in your font picker. The `.woff2` file is not installed system-wide; load it in a web page with `@font-face` instead.

### Install WOFF2 as a Web Font

Browsers load the WOFF2 file through CSS `@font-face` rather than the system font installer. Add this to your stylesheet:

```css
@font-face {
  font-family: "doorsfont";
  src: url("https://cdn.jsdelivr.net/gh/doorswiki/font@main/fonts/ZhongWeiYuanFang-Regular.woff2") format("woff2");
  font-weight: normal;
  font-style: normal;
  font-display: swap;
}
```

Then reference the family anywhere in your CSS:

```css
body {
  font-family: "doorsfont", sans-serif;
}
```

> [!NOTE]
> If you host the file yourself, point `src` at your own copy, e.g. `url("/fonts/ZhongWeiYuanFang-Regular.woff2")`. Keep the `format("woff2")` hint and `font-display: swap` so text stays visible while the font loads.

## Build from Source

The generator script [`src/doors_font_maker.py`](src/doors_font_maker.py) transforms the CJK base glyphs. The distributed fonts also include separately generated Hangul syllables and manually maintained Latin, Polish, and emoji glyphs. The script alone does not reproduce the full release.

```bash
pip install -r requirements.txt

python3 src/doors_font_maker.py \
  SourceHanSansSC-Heavy.otf \
  output/ZhongWeiYuanFang.ttf \
  --name "中维圆方" \
  --merge-latin "DOORS (Revamped).otf"
```

<details>
<summary>CLI options & repository structure</summary>

### Common Options

| Option | Default | Description |
| :--- | :--- | :--- |
| `--chars` | All | Process only the specified characters for quick testing |
| `--seed` | `42` | Random seed |
| `--merge-latin` | None | Merge Latin and emoji glyphs from another font file |
| `--workers` | Auto | Number of parallel worker processes |

### Repository Structure

```text
font/
├── assets/
│   └── specimen.png                      # Font specimen preview
├── fonts/
│   ├── ZhongWeiYuanFang-Regular.ttf   # TrueType font
│   ├── ZhongWeiYuanFang-Regular.otf   # OpenType CFF font
│   ├── ZhongWeiYuanFangMono-Regular.{ttf,otf,woff2}
│   └── ZhongWeiYuanFang-Regular.woff2 # WOFF2 web font
├── src/
│   └── doors_font_maker.py               # Font generation script
├── OFL.txt                               # SIL Open Font License 1.1
├── requirements.txt                      # Python dependencies
├── README.md                             # English documentation
└── README_zh-CN.md                       # Simplified Chinese documentation
```

</details>

## License & Credits

- **License**: Released under the **[SIL Open Font License 1.1](OFL.txt)**. Free for personal, wiki, video, game mod, and commercial use, as well as modification and redistribution (keep `OFL.txt` and copyright notices intact; font files may not be sold by themselves).
- **Website Content**: The website source and content in this repository (HTML, CSS, JavaScript, text, and images) is licensed under **[CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt)**. The font files are not covered by this license and remain under the SIL OFL 1.1.
- **CJK base glyphs**: Derived from [Source Han Sans / Noto Sans CJK](https://github.com/adobe-fonts/source-han-sans) by Adobe / Google (SIL OFL 1.1). The Hangul syllables are adapted from Source Han Sans KR (Copyright 2014–2025 Adobe).
- **Latin and emoji glyphs**: The font also incorporates glyphs from **DARKOVARD**'s `DOORS (Revamped)` (SIL OFL 1.1, with permission) for visual consistency.
- **ZhongWeiYuanFang（中维圆方）** is an independent open-source multilingual font maintained by [DOORS Chinese Wiki](https://zh.doorsgame.wiki). It combines these sources into one font; it is not a direct modification or multilingual fork of `DOORS (Revamped)`.
