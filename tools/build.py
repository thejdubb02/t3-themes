"""Build paste-ready T3 Code themes.

themes/<id>.json holds a theme's colors. art/<id>.png is its drawing.
This writes dist/<id>.json: the theme with the drawing embedded as a WebP
data URI, so it can be pasted into T3's "Add a theme" box on any machine.

Run: python3 tools/build.py
"""
import base64
import io
import json
import pathlib

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
CSS_LIMIT = 100_000  # T3 rejects a theme whose css is longer
SEL = '[data-workspace-area="conversation"]'


def art_uri(path: pathlib.Path) -> str:
    im = Image.open(path).convert("RGBA")
    # Shrink until the data URI leaves room under T3's css limit.
    for height, quality in [(420, 80), (360, 70), (300, 60), (240, 50)]:
        small = im.resize((max(1, im.width * height // im.height), height), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        small.save(buf, "WEBP", quality=quality, method=6)
        uri = "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()
        if len(uri) < CSS_LIMIT - 1_000:
            return uri
    raise SystemExit(f"{path.name}: too large even at 240px")


def build(theme: dict, uri: str) -> dict:
    css = (
        f"{SEL}{{position:relative}}\n"
        f'{SEL}::after{{content:"";position:absolute;inset:0;pointer-events:none;'
        f'background:url("{uri}") right 24px bottom 24px / auto 45% no-repeat;opacity:.16;z-index:0}}'
    )
    assert len(css) < CSS_LIMIT, len(css)
    return {**theme, "css": css}


def main() -> None:
    out = ROOT / "dist"
    out.mkdir(exist_ok=True)
    for src in sorted((ROOT / "themes").glob("*.json")):
        art = ROOT / "art" / f"{src.stem}.png"
        if not art.exists():
            raise SystemExit(f"{src.stem}: no art/{src.stem}.png")
        theme = build(json.loads(src.read_text()), art_uri(art))
        (out / src.name).write_text(json.dumps(theme, indent=2) + "\n")
        print(f"{src.stem}: {len(theme['css']):,} chars of css")


if __name__ == "__main__":
    main()
