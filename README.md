# T3 art themes

Themes for [T3 Code](https://github.com/pingdotgg/t3code) with original artwork.
Each theme has its own colors plus a figure that sits faintly in the corner
of the chat.

## Install a theme

1. Open a file in [`dist/`](dist/) and copy all of it.
2. In T3 Code, open **Add a theme** and paste it into the **Theme JSON** box.
3. Click **Add theme**.

The artwork is built into the file, so nothing else needs downloading.

### Still or animated

Every theme comes in two versions. The file in `dist/` is still. The file in
[`dist/animated/`](dist/animated/) has the same colors and art, plus gentle
motion: snow falling, bubbles rising, gems glowing in turn, the figure
floating. It is plain CSS with no extra downloads, and it stops moving for
anyone whose system is set to reduce motion. You can add both and switch.

## Themes

The previews below are mockups rendered from each theme file, not screenshots
of T3. The figure is shown at full size on the right; in the app it is a faint
watermark behind the chat.

### Model Gauntlet

Orange on graphite. Six stones, one per agent T3 can run: orange Claude, green Codex, white Cursor, blue Antigravity, violet OpenCode, red Grok. Paste [`dist/model-gauntlet.json`](dist/model-gauntlet.json), or [`dist/animated/model-gauntlet.json`](dist/animated/model-gauntlet.json) for the animated one.

![Model Gauntlet preview](previews/model-gauntlet.png)

### Christmas

Holly red on pine green. Paste [`dist/christmas.json`](dist/christmas.json), or [`dist/animated/christmas.json`](dist/animated/christmas.json) for the animated one.

![Christmas preview](previews/christmas.png)

### Night Samurai

Crimson on ink black. Paste [`dist/night-samurai.json`](dist/night-samurai.json), or [`dist/animated/night-samurai.json`](dist/animated/night-samurai.json) for the animated one.

![Night Samurai preview](previews/night-samurai.png)

### Deep Diver

Glowing teal on abyss blue. Paste [`dist/deep-diver.json`](dist/deep-diver.json), or [`dist/animated/deep-diver.json`](dist/animated/deep-diver.json) for the animated one.

![Deep Diver preview](previews/deep-diver.png)

### Space Raccoon

Orange on deep space. Paste [`dist/space-raccoon.json`](dist/space-raccoon.json), or [`dist/animated/space-raccoon.json`](dist/animated/space-raccoon.json) for the animated one.

![Space Raccoon preview](previews/space-raccoon.png)

### Mech Pilot

Hazard yellow on gunmetal. Paste [`dist/mech-pilot.json`](dist/mech-pilot.json), or [`dist/animated/mech-pilot.json`](dist/animated/mech-pilot.json) for the animated one.

![Mech Pilot preview](previews/mech-pilot.png)

### Plumber

Red on navy. Paste [`dist/plumber.json`](dist/plumber.json), or [`dist/animated/plumber.json`](dist/animated/plumber.json) for the animated one.

![Plumber preview](previews/plumber.png)

### Hero's Triangle

Gold on forest green. Paste [`dist/hero-triangle.json`](dist/hero-triangle.json), or [`dist/animated/hero-triangle.json`](dist/animated/hero-triangle.json) for the animated one.

![Hero's Triangle preview](previews/hero-triangle.png)

### Fellowship

Old gold on parchment brown. Paste [`dist/fellowship.json`](dist/fellowship.json), or [`dist/animated/fellowship.json`](dist/animated/fellowship.json) for the animated one.

![Fellowship preview](previews/fellowship.png)

### Twin Scimitars

Lavender on deep violet. Paste [`dist/twin-scimitars.json`](dist/twin-scimitars.json), or [`dist/animated/twin-scimitars.json`](dist/animated/twin-scimitars.json) for the animated one.

![Twin Scimitars preview](previews/twin-scimitars.png)

### Chompy

Yellow on arcade black. Paste [`dist/chompy.json`](dist/chompy.json), or [`dist/animated/chompy.json`](dist/animated/chompy.json) for the animated one.

![Chompy preview](previews/chompy.png)

### Bricks

Cyan on midnight blue. Paste [`dist/bricks.json`](dist/bricks.json), or [`dist/animated/bricks.json`](dist/animated/bricks.json) for the animated one.

![Bricks preview](previews/bricks.png)

### Floating Castle

Sky blue on steel. Paste [`dist/floating-castle.json`](dist/floating-castle.json), or [`dist/animated/floating-castle.json`](dist/animated/floating-castle.json) for the animated one.

![Floating Castle preview](previews/floating-castle.png)

### Yak Shave

Warm cream on dark brown. A tired developer shaving a very patient yak. Paste [`dist/yak-shave.json`](dist/yak-shave.json), or [`dist/animated/yak-shave.json`](dist/animated/yak-shave.json) for the animated one.

![Yak Shave preview](previews/yak-shave.png)

### GPU Hoard

Glowing green on near-black. A smug dragon asleep on its pile of graphics cards. Paste [`dist/gpu-dragon.json`](dist/gpu-dragon.json), or [`dist/animated/gpu-dragon.json`](dist/animated/gpu-dragon.json) for the animated one.

![GPU Hoard preview](previews/gpu-dragon.png)

### Friendly Mask

Teal on deep purple. A many-eyed cosmic blob hiding behind a tiny smiley mask. Paste [`dist/smiley-mask.json`](dist/smiley-mask.json), or [`dist/animated/smiley-mask.json`](dist/animated/smiley-mask.json) for the animated one.

![Friendly Mask preview](previews/smiley-mask.png)

### All Fine

Fire orange on charcoal. A cat sips coffee while the servers burn. Paste [`dist/all-fine.json`](dist/all-fine.json), or [`dist/animated/all-fine.json`](dist/animated/all-fine.json) for the animated one.

![All Fine preview](previews/all-fine.png)

## Make a theme

- `themes/<id>.json`: the colors, in T3's theme format.
- `art/<id>.png`: the figure, on a transparent background.
- `python3 tools/build.py` (needs Pillow) writes `dist/<id>.json`.
- `python3 tools/preview.py` (needs Chromium) writes `previews/<id>.png`.
- New art: `tools/art_generate.py` holds the prompts (OpenRouter image model), and
  `tools/art_prep.py` removes the background and crops.

The artwork is AI-generated and made for this project. Do not add art copied
from games, films or other people's characters, and keep logos and text out
of it.

## License

MIT
