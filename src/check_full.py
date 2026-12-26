"""Validate the six full release assets before uploading."""
import json
import sys
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont


def check(directory):
    mapping = Path(__file__).parent / "icons/mapping.json"
    icons = {ord(r["emoji"]) for r in json.loads(mapping.read_text("utf-8-sig"))}
    assert len(icons) == 18
    repertoire = None
    for suffix in ("", "Mono"):
        for ext in ("ttf", "otf", "woff2"):
            path = directory / f"ZhongWeiYuanFang{suffix}-Regular.{ext}"
            font = TTFont(path)
            assert font["name"].getDebugName(6) == path.stem
            cmap = font.getBestCmap()
            if repertoire is None:
                repertoire = set(cmap)
            assert len(cmap) >= 44951 and set(cmap) == repertoire
            glyphs = font.getGlyphSet()
            for u in icons:
                pen = BoundsPen(glyphs)
                glyphs[cmap[u]].draw(pen)
                assert pen.bounds, (path, u)
            metrics = font["hmtx"]
            assert bool(font["post"].isFixedPitch) == bool(suffix)
            if suffix:
                assert all(w in (0, 540, 1080) for w, _ in metrics.metrics.values())
                assert all(metrics[cmap[u]][0] == 540 for u in range(32, 127))
                assert all(metrics[cmap[u]][0] == 1080 for u in icons | {0x4E2D})
            else:
                assert "GSUB" in font and "GPOS" in font
            print(path, len(cmap), flush=True)


if __name__ == "__main__":
    check(Path(sys.argv[1]))
