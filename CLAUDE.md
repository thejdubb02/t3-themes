# t3-themes

Art themes for T3 Code. Started 2026-12-01.

- `themes/<id>.json` colors, `art/<id>.png` figure, `tools/build.py` writes `dist/<id>.json`.
- `dist/` is committed on purpose: it is what people copy and paste.
- Every theme ships still (`dist/<id>.json`) and animated (`dist/animated/<id>.json`, from `motion/<id>.json`). A new theme needs both. Art parts that move on their own go in `art/<id>.fx<N>.png` with the rest in `art/<id>.base.png`.
- T3 caps a theme's `css` at 100,000 characters; build.py shrinks the art to fit.
- Art is AI-generated and must be original. Prompts for new art must say to invent
  the face, costume and proportions and not resemble any famous character.
- No logos, brand marks or text in the art.
- Theme names must not be trademarks or character names; a loose nod is fine.
- `previews/<id>.png` comes from `tools/preview.py`; rerun it after changing a theme.
