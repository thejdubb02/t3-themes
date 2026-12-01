"""Build paste-ready T3 Code themes.

themes/<id>.json holds a theme's colors. art/<id>.png is its drawing.
This writes dist/<id>.json: the theme with the drawing embedded as a WebP
data URI, so it can be pasted into T3's "Add a theme" box on any machine.

motion/<id>.json, when present, also gives an animated build in
dist/animated/<id>.json: the figure floats and small particles (bubbles,
snow, petals, glows, sparkles) move over it, all in plain CSS. Art layers
that move on their own sit in art/<id>.fx<N>.png, with the figure minus
those layers in art/<id>.base.png.

Run: python3 tools/build.py
"""
import base64
import io
import json
import math
import pathlib
from functools import partial

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
CSS_LIMIT = 100_000  # T3 rejects a theme whose css is longer
SEL = '[data-workspace-area="conversation"]'


SIZES = [(420, 80), (360, 70), (300, 60), (240, 50)]


def webp(im: Image.Image, height: int, quality: int) -> str:
    small = im.resize((max(1, im.width * height // im.height), height), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    small.save(buf, "WEBP", quality=quality, method=6)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()


def art_uri(path: pathlib.Path) -> str:
    im = Image.open(path).convert("RGBA")
    # Shrink until the data URI leaves room under T3's css limit.
    for height, quality in SIZES:
        uri = webp(im, height, quality)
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


# ---- animated build ----------------------------------------------------
# ::before holds the figure, ::after the moving layers (painted on top of it,
# a little stronger so small particles still read).
EXT = 1.3        # the particle layer is 30% taller than the figure, so things can rise above it
ART = 100 / EXT  # figure height as % of the particle layer
STEP = 2         # keyframe every 2% of the cycle


def rgba(color: str, alpha: float) -> str:
    r, g, b = (int(color[i:i + 2], 16) for i in (1, 3, 5))
    return f"rgba({r},{g},{b},{alpha})"


def gradients(shape: str, color: str) -> list[tuple[str, float, float]]:
    """(gradient, width factor, height factor) per layer of one particle."""
    soft = lambda a, stop: f"radial-gradient(closest-side,{rgba(color, a)},{rgba(color, 0)} {stop}%)"
    return {
        "bubble": [(f"radial-gradient(closest-side,{rgba(color, 0)} 55%,{rgba(color, .95)} 70%,"
                    f"{rgba(color, .2)} 88%,{rgba(color, 0)})", 1, 1)],
        "dot": [(f"radial-gradient(closest-side,{rgba(color, 1)} 45%,{rgba(color, 0)})", 1, 1)],
        "glow": [(f"radial-gradient(closest-side,{rgba(color, 1)} 15%,{rgba(color, .55)} 45%,{rgba(color, 0)})", 1, 1)],
        "petal": [(f"radial-gradient(closest-side,{rgba(color, 1)} 50%,{rgba(color, 0)})", 1, .55)],
        "star": [(soft(1, 100), 1, .16), (soft(1, 100), .16, 1), (soft(.8, 100), .35, .35)],
    }[shape]


def twinkle(x: float, y: float, k: float):
    return x, y, math.sin(math.pi * k)


def rise(x0: float, y0: float, top: float, wob: float, i: int, k: float):
    return x0 + wob * math.sin(k * 9 + i * 3), y0 - k * top, min(1, k * 8)


def fall(x: float, drift: float, i: int, k: float):
    return x + drift * math.sin(k * 6 + i), -5 + k * 105, min(1, k * 10, (1 - k) * 10)


def particles(spec: dict, w: int, h: int):
    """Yield (shape, color, size, start, life, track); track(k) gives (x%, y%, scale) at age k in 0..1.

    x/y are the particle centre in % of the particle layer; size is its width in % of that layer;
    start and life are in % of the cycle.
    """
    def px(x):
        return x / w * 100

    def py(y):
        return (100 - ART) + y / h * ART

    for p in spec.get("particles", []):
        kind, life, n = p["kind"], p["life"], p.get("count", 1)
        if kind == "twinkle":
            stagger = p.get("stagger", 100 / len(p["points"]))
            for i, (x, y, color) in enumerate(p["points"]):
                yield p["shape"], color, p["size"], i * stagger, life, partial(twinkle, px(x), py(y))
        elif kind == "rise":
            x0, y0 = px(p["from"][0]), py(p["from"][1])
            for i in range(n):
                track = partial(rise, x0, y0, y0 * p.get("height", 1), p.get("wobble", 2.2), i)
                yield p["shape"], p["color"], p["size"] * (.85, .7, 1.0)[i % 3], i * p["window"] / n, life, track
        elif kind == "fall":
            a, b = px(p["area"][0]), px(p["area"][1])
            for i in range(n):
                track = partial(fall, a + (b - a) * ((i * 0.618 + .1) % 1), p.get("drift", 4), i)
                yield p["shape"], p["color"], p["size"] * (1, .7, .85, .6)[i % 4], i * 100 / n, life, track


def at(start: float, life: float, track, t: float):
    """(x, y, scale) at cycle % t; a hidden particle holds its nearest end, at scale 0."""
    age = (t - start) % 100
    if age <= life:
        return track(age / life)
    x, y, _ = track(1 if age - life < 100 - age else 0)
    return x, y, 0


def keyframes(tracks: list, sprites: list) -> list[str]:
    frames = []
    for t in range(0, 101, STEP):
        pos, siz = [], []
        for start, life, track, (lw, lh) in tracks:
            x, y, sc = at(start, life, track, t)
            sw, sh = lw * sc, lh * sc
            # background-position % for a layer whose top-left sits at (x - sw/2, y - sh/2)
            pos.append(f"{(x - sw / 2) / (100 - sw) * 100:.1f}% {(y - sh / 2) / (100 - sh) * 100:.1f}%")
            siz.append(f"{sw:.2f}% {sh:.2f}%" if sc > 0 else "0 0")
        for sp in sprites:
            dy = sp["bob"] * math.sin(t / 100 * 4 * math.pi + sp["phase"])
            pos.append(f"0% {100 + dy / (100 - ART) * 100:.1f}%")
            siz.append(f"100% {ART:.2f}%")
        frames.append(f"{t}%{{background-position:{','.join(pos)};background-size:{','.join(siz)}}}")
    return frames


def animated(theme: dict, sid: str, spec: dict) -> dict:
    src = ROOT / "art" / f"{sid}.png"
    base = ROOT / "art" / f"{sid}.base.png"
    body = Image.open(base if base.exists() else src).convert("RGBA")
    fx = [Image.open(f).convert("RGBA") for f in sorted((ROOT / "art").glob(f"{sid}.fx*.png"))]
    w, h = body.size
    ar = w / (h * EXT)  # particle layer width / height
    cyc, name = spec["cycle"], f"t3a-{sid}"

    imgs, tracks = [], []
    for shape, color, size, start, life, track in particles(spec, w, h):
        for grad, fw, fh in gradients(shape, color):
            imgs.append(grad)
            tracks.append((start, life, track, (size * fw, size * fh * ar)))
    frames = keyframes(tracks, spec.get("sprites", []))
    rest = ["0% 0%"] * len(imgs)

    sprite_size = [f"100% {ART:.2f}%"] * len(fx)
    still_pos = ",".join(rest + ["0% 100%"] * len(fx))
    still_size = ",".join(["0 0"] * len(rest) + sprite_size)
    fl = spec.get("float", 0)
    for height, quality in SIZES:
        layers = imgs + [f'url("{webp(f, height, quality)}")' for f in fx]
        css = (
            f"{SEL}{{position:relative}}\n"
            f'{SEL}::before,{SEL}::after{{content:"";position:absolute;right:24px;bottom:24px;height:45%;'
            f"aspect-ratio:{w}/{h};pointer-events:none;opacity:.16;z-index:0;background-repeat:no-repeat}}\n"
            f'{SEL}::before{{background-image:url("{webp(body, height, quality)}");background-size:100% 100%'
            + (f";animation:{name}-f {cyc / 2:g}s ease-in-out infinite alternate}}\n"
               f"@keyframes {name}-f{{from{{transform:translateY({fl:g}%)}}to{{transform:translateY(-{fl:g}%)}}}}\n"
               if fl else "}\n")
        )
        if layers:
            css += (
                f"{SEL}::after{{height:{45 * EXT:.1f}%;aspect-ratio:{w}/{h * EXT:.0f};will-change:transform;opacity:.24;"
                f"background-image:{','.join(layers)};background-size:{still_size};background-position:{still_pos};"
                f"animation:{name} {cyc:g}s linear infinite}}\n"
                f"@keyframes {name}{{{''.join(frames)}}}\n"
            )
        css += f"@media (prefers-reduced-motion:reduce){{{SEL}::before,{SEL}::after{{animation:none}}}}"
        if len(css) < CSS_LIMIT:
            return {**theme, "name": f"{theme['name']} (Animated)", "css": css}
    raise SystemExit(f"{sid}: animated css too large even at 240px")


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
        motion = ROOT / "motion" / src.name
        if motion.exists():
            (out / "animated").mkdir(exist_ok=True)
            anim = animated(json.loads(src.read_text()), src.stem, json.loads(motion.read_text()))
            (out / "animated" / src.name).write_text(json.dumps(anim, indent=2) + "\n")
            print(f"{src.stem} (animated): {len(anim['css']):,} chars of css")


if __name__ == "__main__":
    main()
