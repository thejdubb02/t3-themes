# T3 art themes

Themes for [T3 Code](https://github.com/pingdotgg/t3code) with original artwork.
Each theme has its own colors plus a figure that sits faintly in the corner
of the chat.

## Install a theme

1. Open a file in [`dist/`](dist/) and copy all of it.
2. In T3 Code, open **Add a theme** and paste it into the **Theme JSON** box.
3. Click **Add theme**.

The artwork is built into the file, so nothing else needs downloading.

## Themes

The previews below are mockups rendered from each theme file, not screenshots
of T3. The figure is shown at full size on the right; in the app it is a faint
watermark behind the chat.

### Model Gauntlet

Orange on graphite. Six stones, one per agent T3 can run: orange Claude, green Codex, white Cursor, blue Antigravity, violet OpenCode, red Grok. Paste [`dist/model-gauntlet.json`](dist/model-gauntlet.json).

![Model Gauntlet preview](previews/model-gauntlet.png)

### Christmas

Holly red on pine green. Paste [`dist/christmas.json`](dist/christmas.json).

![Christmas preview](previews/christmas.png)

### Night Samurai

Crimson on ink black. Paste [`dist/night-samurai.json`](dist/night-samurai.json).

![Night Samurai preview](previews/night-samurai.png)

### Deep Diver

Glowing teal on abyss blue. Paste [`dist/deep-diver.json`](dist/deep-diver.json).

![Deep Diver preview](previews/deep-diver.png)

### Space Raccoon

Orange on deep space. Paste [`dist/space-raccoon.json`](dist/space-raccoon.json).

![Space Raccoon preview](previews/space-raccoon.png)

### Mech Pilot

Hazard yellow on gunmetal. Paste [`dist/mech-pilot.json`](dist/mech-pilot.json).

![Mech Pilot preview](previews/mech-pilot.png)

### Plumber

Red on navy. Paste [`dist/plumber.json`](dist/plumber.json).

![Plumber preview](previews/plumber.png)

### Hero's Triangle

Gold on forest green. Paste [`dist/hero-triangle.json`](dist/hero-triangle.json).

![Hero's Triangle preview](previews/hero-triangle.png)

### Fellowship

Old gold on parchment brown. Paste [`dist/fellowship.json`](dist/fellowship.json).

![Fellowship preview](previews/fellowship.png)

### Twin Scimitars

Lavender on deep violet. Paste [`dist/twin-scimitars.json`](dist/twin-scimitars.json).

![Twin Scimitars preview](previews/twin-scimitars.png)

### Chompy

Yellow on arcade black. Paste [`dist/chompy.json`](dist/chompy.json).

![Chompy preview](previews/chompy.png)

### Bricks

Cyan on midnight blue. Paste [`dist/bricks.json`](dist/bricks.json).

![Bricks preview](previews/bricks.png)

### Floating Castle

Sky blue on steel. Paste [`dist/floating-castle.json`](dist/floating-castle.json).

![Floating Castle preview](previews/floating-castle.png)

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
