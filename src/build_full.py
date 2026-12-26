"""Build full Regular and Mono from the repository's proportional TTF and icon source."""
import json
import unicodedata
from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src/icons"
OUT = ROOT / "build/full"
BASE = "ZhongWeiYuanFang"
# Dedicated narrow outlines keep the notches open at text sizes.
OUTLINES = {
    "i": [(78,466),(310,483),(343,455),(339,74),(450,77),(465,57),
          (462,-47),(82,-55),(72,-38),(74,67),(191,73),(186,348),(79,342)],
    "l": [(80,711),(301,726),(325,707),(322,122),(351,84),(454,87),
          (462,65),(452,-46),(275,-57),(184,22),(172,577),(81,573)],
    "j": [(93,463),(392,480),(419,453),(410,-168),(317,-253),(108,-257),
          (70,-219),(74,-106),(215,-112),(256,-78),(259,344),(94,337)],
    "m": [(34,-46),(29,466),(128,478),(149,443),(217,480),(286,474),
          (326,437),(398,481),(462,473),(508,414),(513,-41),(399,-52),
          (388,327),(352,340),(325,315),(327,-45),(217,-54),(209,322),
          (177,340),(147,316),(150,-49)],
    "w": [(23,458),(44,476),(151,467),(174,197),(224,383),(303,401),
          (324,380),(366,192),(393,471),(507,481),(517,457),(446,-38),
          (332,-53),(271,155),(208,-43),(94,-54)],
    "W": [(30,686),(45,706),(120,706),(163,664),(180,302),(232,532),
          (301,549),(319,536),(366,305),(395,702),(412,725),(502,730),
          (514,714),(445,-36),(345,-52),(331,-38),(268,255),(199,-58),
          (105,-70),(91,-54)],
    "M": [(30,-48),(64,706),(78,720),(178,730),(194,715),(267,378),
          (345,714),(363,729),(464,717),(480,696),(511,-43),(402,-60),
          (387,-44),(380,361),(309,107),(287,95),(229,111),(161,362),
          (154,-51),(138,-69),(43,-65)],
}


def mono(font):
    for tag in ("GPOS", "GSUB", "GDEF", "kern"):
        if tag in font:
            del font[tag]
    for n in font["name"].names:
        family = ("中维圆方" if n.langID in (2052, 33) else BASE) + " Mono"
        ps = BASE + "Mono-Regular"
        value = {1: family, 16: family, 3: "DOORS;" + ps, 4: family + " Regular", 6: ps}.get(n.nameID)
        if value:
            n.string = value.encode(n.getEncoding())
    glyf = font["glyf"]
    metrics = font["hmtx"].metrics
    reverse = {k: chr(u) for u, k in font.getBestCmap().items()}
    for name, (width, left) in list(metrics.items()):
        char = reverse.get(name, chr(0))
        if not width or unicodedata.category(char) in ("Mn", "Me", "Cf"):
            metrics[name] = (0, left)
            continue
        wide = ord(char) in icons or unicodedata.east_asian_width(char) in "FW"
        wide |= ord(char) >= 0x2000 and width >= 900 and not 0xff61 <= ord(char) <= 0xffdc
        target = 1080 if wide else 540
        glyph = glyf[name]
        if char in OUTLINES:
            pen = TTGlyphPen(None)
            pen.moveTo(OUTLINES[char][0])
            for point in OUTLINES[char][1:]:
                pen.lineTo(point)
            pen.closePath()
            if char in ("i", "j"):
                x = 263 if char == "i" else 335
                pen.moveTo((x-76, 555))
                for dx, y in [(-80,682),(-54,711),(66,719),(80,692),(76,560)]:
                    pen.lineTo((x+dx, y))
                pen.closePath()
            glyph = glyf[name] = pen.glyph()
            glyph.recalcBounds(glyf)
            left = glyph.xMin
        elif glyph.numberOfContours:
            if glyph.isComposite():
                raise ValueError("Expected flattened base outlines")
            span = glyph.xMax - glyph.xMin
            scale = min(1, (target - (6 if wide else 42)) / max(span, 1))
            # Use consistent side bearings for Latin bases and their accented forms.
            if not wide and unicodedata.name(char, "").startswith("LATIN "):
                base = unicodedata.normalize("NFD", char)[0]
                limit = 474 if base.isupper() else 454
                if base in ("R", "S"):
                    limit = 502
                scale = min(1.16, limit / max(span, 1))
            # The two Cyrillic O glyphs form a pair of doors in the wordmark.
            vertical = 1
            if char in ("О", "о"):
                scale = (492 if char == "О" else 500) / span
                vertical = 0.96 if char == "О" else 0.945
            glyph.coordinates.scale((scale, vertical))
            if vertical != 1:
                glyph.coordinates.translate((0, 16 if char == "О" else 26))
            glyph.coordinates.translate(((target-scale*(glyph.xMax+glyph.xMin))/2, 0))
            # Balance the open diagonals without pair kerning or changing cell width.
            if char in ("R", "S"):
                glyph.coordinates.translate((9 if char == "R" else -9, 0))
            glyph.coordinates.toInt()
            glyph.recalcBounds(glyf)
            left = glyph.xMin
        metrics[name] = (target, left)
    # Fit the original interlocking RS diagonals into two fixed cells.
    from copy import deepcopy
    from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

    r, s = (font.getBestCmap()[ord(c)] for c in "RS")
    for name, origin in ((r, 25), (s, -47)):
        alt = name + ".pair"
        glyph = glyf[alt] = deepcopy(glyf[name])
        glyph.coordinates.translate((-glyph.xMin, 0))
        glyph.coordinates.scale((562 / (glyph.xMax - glyph.xMin), 1))
        glyph.coordinates.translate((origin, 0))
        glyph.coordinates.toInt()
        glyph.recalcBounds(glyf)
        metrics[alt] = (540, glyph.xMin)
    addOpenTypeFeaturesFromString(font, f"""
        languagesystem DFLT dflt;
        languagesystem latn dflt;
        feature calt {{
            lookup FitR {{ sub {r}' {s} by {r}.pair; }} FitR;
            lookup FitS {{ sub {r}.pair {s}' by {s}.pair; }} FitS;
        }} calt;
    """)
    font["post"].isFixedPitch = 1
    font["OS/2"].panose.bProportion = 9


def save_otf(font, path, fixed):
    glyphs = font.getGlyphSet()
    strings = {}
    for name in font.getGlyphOrder():
        pen = T2CharStringPen(font["hmtx"][name][0], glyphs)
        glyphs[name].draw(pen)
        strings[name] = pen.getCharString()
    for tag in ("glyf", "loca", "gasp", "fpgm", "prep", "cvt "):
        if tag in font:
            del font[tag]
    font["maxp"].tableVersion = 0x5000
    font["post"].formatType = 3.0
    builder = FontBuilder(font=font)
    builder.isTTF = False
    names = font["name"]
    builder.setupCFF(path.stem, dict(FamilyName=names.getDebugName(1),
                     FullName=names.getDebugName(4), Weight="Regular",
                     isFixedPitch=fixed), strings, {})
    font.save(path)


def build(fixed):
    font = TTFont(ROOT / "fonts" / (BASE + "-Regular.ttf"))
    cmap = font.getBestCmap()
    for u, key in icons.items():
        name = cmap.get(u, "icon%X" % u)
        font["glyf"][name] = donor["glyf"][key]
        font["hmtx"][name] = donor["hmtx"][key]
        for table in font["cmap"].tables:
            if table.isUnicode() and (u < 65536 or table.format == 12):
                table.cmap[u] = name
    if fixed:
        mono(font)
    path = OUT / (BASE + ("Mono" if fixed else "") + "-Regular.ttf")
    font.save(path)
    print(path, flush=True)
    web = TTFont(path)
    web.flavor = "woff2"
    web.save(path.with_suffix(".woff2"))
    save_otf(TTFont(path), path.with_suffix(".otf"), fixed)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for fixed in (True, False):
        donor = TTFont(SOURCE / "ZhongWeiYuanFang-Icons-Regular.ttf")
        icons = donor.getBestCmap()
        assert set(icons) == {ord(row["emoji"]) for row in json.loads((SOURCE / "mapping.json").read_text("utf-8-sig"))}
        build(fixed)
