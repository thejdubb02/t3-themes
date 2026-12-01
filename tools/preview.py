"""Render previews/<id>.png: a mockup of T3 Code in each built theme.

Drawn from dist/<id>.json (its colors and its css), so the preview cannot
drift from what people paste. It is a mockup, not a T3 screenshot. The
figure is also shown at full strength on the right, since the in-app
watermark is faint by design.

Needs a Chromium binary: set CHROME, or it uses Playwright's cached one.
Run after tools/build.py: python3 tools/preview.py
"""
import glob
import html
import json
import os
import pathlib
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHROME = os.environ.get("CHROME") or next(
    iter(sorted(glob.glob(os.path.expanduser("~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome")))), "chromium")

PAGE = """<!doctype html><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0}}
body{{width:1200px;height:640px;display:flex;font:14px/1.5 system-ui,sans-serif;background:{canvas};color:{text}}}
.app{{width:820px;display:flex;border-right:1px solid {border}}}
aside{{width:220px;background:{sidebar};border-right:1px solid {sidebarBorder};padding:16px 10px;color:{sidebarForeground}}}
aside h4{{font-size:11px;letter-spacing:.08em;color:{sidebarMutedForeground};margin:4px 8px 8px}}
.row{{padding:7px 10px;border-radius:6px;margin-bottom:2px;color:{sidebarMutedForeground}}}
.row.on{{background:{sidebarRowSelected};color:{sidebarForeground}}}
main{{flex:1;display:flex;flex-direction:column;background:{surface}}}
header{{padding:12px 20px;border-bottom:1px solid {border};font-weight:600}}
[data-workspace-area="conversation"]{{flex:1;padding:20px;display:flex;flex-direction:column;gap:14px}}
.msg{{position:relative;z-index:1;max-width:460px}}
.you{{align-self:flex-end;background:{surfaceRaised};padding:10px 14px;border-radius:12px}}
code{{display:block;background:{codeBackground};border:1px solid {border};padding:10px;border-radius:8px;
 margin-top:8px;font:12px ui-monospace,monospace;color:{text}}}
.muted{{color:{textMuted};font-size:12px}}
.composer{{margin:0 20px 20px;background:{input};border:1px solid {border};border-radius:12px;padding:12px 14px;
 display:flex;justify-content:space-between;align-items:center;color:{textMuted};position:relative;z-index:1}}
.send{{background:{accent};color:{accentForeground};border-radius:8px;padding:6px 14px;font-weight:600}}
.side{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px}}
.side img{{max-height:470px;max-width:330px}}
.side b{{font-size:20px}}
.chip{{display:inline-block;width:14px;height:14px;border-radius:4px;background:{accent};vertical-align:-2px;margin-right:6px}}
{css}
</style>
<div class="app"><aside><h4>THREADS</h4>
<div class="row on">Fix login redirect</div><div class="row">Add dark mode toggle</div>
<div class="row">Refactor billing</div><div class="row">Write release notes</div></aside>
<main><header>Fix login redirect</header>
<div data-workspace-area="conversation">
<div class="msg you">Login sends people back to the home page. Can you fix it?</div>
<div class="msg">Found it. The redirect drops the <b>next</b> parameter.
<code>return redirect(request.args.get("next", "/"))</code>
<div class="muted">Edited auth.py, 1 file changed</div></div>
</div>
<div class="composer">Ask anything...<span class="send">Send</span></div></main></div>
<div class="side"><img src="{art}"><b>{name}</b><span class="muted">Mockup preview, not a screenshot</span></div>
"""


def main() -> None:
    out = ROOT / "previews"
    out.mkdir(exist_ok=True)
    for src in sorted((ROOT / "dist").glob("*.json")):
        t = json.loads(src.read_text())
        page = PAGE.format(**t["colors"], canvas=t["canvas"], accent=t["accent"], css=t["css"],
                           name=html.escape(t["name"]), art=(ROOT / "art" / f"{src.stem}.png").as_uri())
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
            f.write(page)
        png = out / f"{src.stem}.png"
        subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--allow-file-access-from-files", "--window-size=1200,640",
                        f"--screenshot={png}", f"file://{f.name}"], check=True, capture_output=True)
        os.unlink(f.name)
        print(png.relative_to(ROOT))


if __name__ == "__main__":
    main()
