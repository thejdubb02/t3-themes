#!/usr/bin/env python3
"""Draw theme art through OpenRouter. Run by hand, not part of any theme.

    OPENROUTER_API_KEY=... python3 tools/art_generate.py [name ...]
    python3 tools/art_prep.py raw/<name>.png art/<name>.png

Key: OpenRouter child key `t3-themes-art`, $5 hard cap, in Vaultwarden as
"OpenRouter - t3-themes-art (child key)". About seven cents an image.

Two things matter. ORIGINAL tells the model to invent the design; without it
an archetype prompt returns the famous copyrighted character. The magenta
field is keyed out by art_prep.py, because the models do not return real
transparency. NOT_CHARACTER lists subjects that are objects, not people,
which skip ORIGINAL (it says "character" and the model then adds a person).
"""

from __future__ import annotations

import base64
import json
import os
import sys
import urllib.request
from pathlib import Path

OUT = Path(os.environ.get("ART_OUT", Path(__file__).resolve().parents[1] / "raw"))
MODEL = os.environ.get("ART_MODEL", "google/gemini-3.1-flash-image")
KEY_COLOUR = "pure vivid magenta (#FF00FF)"

STYLE = (
    "Clean hand-drawn anime illustration, modern digital anime style. "
    "Crisp confident line art, flat cel shading with one clear shadow tone, "
    "vivid saturated colour. Full body, single character, standing, facing the "
    "viewer, centred, head to toe fully inside the frame with a small margin. "
    f"The background must be a completely flat solid field of {KEY_COLOUR} "
    "with absolutely nothing else in it: no scenery, no ground, no shadow on "
    "the ground, no gradient, no border, no text, no watermark, no signature. "
    "Do not use magenta anywhere on the character itself. "
    "Bold readable silhouette, strong shapes, no tiny fussy detail."
)

# The guardrail. Asked plainly for an archetype, the model returns the famous
# copyrighted character line for line. The archetype is ours; the likeness is not.
ORIGINAL = (
    " This must be an ORIGINAL character design. Do NOT draw, copy, trace or "
    "closely resemble any existing video game, anime, film or book character, "
    "and do not reproduce anyone's mascot. Take only the broad archetype and "
    "invent the face, the costume details, the hair and the proportions fresh. "
    "It should read as a new character a fan might have designed, clearly not "
    "the famous one."
)

SUBJECTS = {
    "model-gauntlet": (
        "A single futuristic armoured gauntlet raised upright as a clenched "
        "fist, seen from the back of the hand, cut off cleanly at the "
        "forearm with no sleeve and no person. Dark matte graphite and "
        "black armour plates with thin glowing white seams, a clean modern "
        "sci-fi design. Six large round glowing gemstones are set in a "
        "single vertical row down the centre of the forearm cuff. The six "
        "gems MUST be six vividly different colours, top to bottom: bright "
        "orange, emerald green, pure white, electric blue, violet purple, "
        "crimson red. Each gem glows its own colour. No gold, no bronze, no "
        "gems on the knuckles. No text, no letters, no logos or symbols."
    ),
    "night-samurai": (
        "An original character: a lone wandering swordsman in a long dark "
        "charcoal coat over layered black and deep red robes, a wide woven "
        "straw hat tilted low, a red scarf trailing in the wind, a curved "
        "sword in a black lacquered scabbard at the hip, one hand resting on "
        "the hilt. Thin glowing neon-red trim on the coat edges. Calm, "
        "watchful."
    ),
    "deep-diver": (
        "An original character: a deep sea diver in an old brass diving "
        "helmet with three round glass portholes, a patched canvas diving "
        "suit in teal and rust, heavy lead boots and a coiled air hose. Two "
        "small glowing cyan jellyfish float beside the diver. Curious and "
        "brave."
    ),
    "space-raccoon": (
        "An original character: a small cheerful raccoon standing upright in "
        "a white and orange spacesuit with a clear round bubble helmet, a "
        "chunky orange backpack, mission patches with only simple shapes, "
        "holding a tiny wrench. Big bright eyes, striped tail poking out of "
        "the suit. Playful."
    ),
    "mech-pilot": (
        "An original design: a compact chunky bipedal walking mech robot "
        "suit, hazard yellow and gunmetal grey armour plates with black and "
        "yellow warning stripes, a glass cockpit dome on top with a small "
        "pilot visible inside, big rounded feet, stubby hydraulic arms. "
        "Sturdy and friendly."
    ),
    "twin-scimitars": (
        "An original character: a lean MALE dark elf ranger, clearly a man, "
        "with deep charcoal-violet skin, short-to-shoulder length white "
        "hair, glowing lavender eyes and long pointed ears. Dark purple "
        "studded leather armour under a deep indigo hooded cloak with a "
        "silver clasp. Wielding two curved silver scimitars, one in each "
        "hand, held low at his sides. A large sleek black panther with "
        "glowing green eyes stands beside his legs, loyal and alert. "
        "Agile, watchful. The man and the panther are both fully in frame."
    ),
    "christmas": (
        "An original character: a jolly round winter gift-giver with rosy "
        "cheeks, a big curly white beard and a deep red coat trimmed with "
        "white fur, a green and gold patterned scarf, a wide black belt with "
        "a brass buckle, black boots, carrying an overflowing sack of "
        "wrapped presents over one shoulder, one hand waving. A small sprig "
        "of holly on the hat. Warm and merry."
    ),
    "yak-shave": (
        "An original character: a tired young software developer in a plain "
        "brown hoodie and jeans, messy hair, dark circles under the eyes, "
        "standing beside a huge shaggy long-haired yak and carefully running "
        "a small electric razor along its side. A neat shaved strip shows on "
        "the yak and tufts of cream fur drift down. The yak stands calmly with "
        "a flat, deeply unimpressed expression. Warm browns and creams. The "
        "person and the yak stand close together and are both fully in frame. "
        "No text, no letters, no logos anywhere."
    ),
    "gpu-dragon": (
        "An original character: a smug chubby dragon with dark scales and a "
        "few glowing green markings, curled up asleep with a satisfied grin "
        "on top of a tight heaped pile of plain generic computer graphics "
        "cards with cooling fans, hoarded like treasure. The cards are blank "
        "dark boxes with small glowing green lights, with no brand marks, no "
        "logos, no labels, no text, no letters anywhere. The dragon and its "
        "pile form one compact rounded shape, fully in frame."
    ),
    "smiley-mask": (
        "An original creature: a huge amorphous cosmic blob monster made of "
        "dark purple and teal flesh, covered in many glowing eyes of different "
        "sizes, with a few short tentacles. Its two front tentacles hold up a "
        "tiny plain round yellow mask with a simple cheerful smiling face in "
        "front of itself. Eerie but faintly comic. Compact rounded silhouette, "
        "fully in frame. No text, no letters, no logos."
    ),
    "all-fine": (
        "An original character: a calm grey tabby CAT (not a dog) sitting "
        "upright on an office chair at a small desk, holding a plain white "
        "mug with no writing on it and calmly sipping coffee, eyes half "
        "closed, perfectly relaxed. Directly behind and beside the cat are two "
        "short computer server racks with bright orange flames and a little "
        "smoke coming out of them. No hat. The cat, desk and racks sit close "
        "together in one compact group, fully in frame. No text, no letters, "
        "no logos, no words on the mug or anywhere else."
    ),
}

NOT_CHARACTER = {"model-gauntlet"}


def generate(name: str, prompt: str) -> tuple[Path, dict]:
    body = json.dumps({
        "model": MODEL,
        "modalities": ["image", "text"],
        "messages": [{"role": "user", "content": f"{prompt}{'' if name in NOT_CHARACTER else ORIGINAL}\n\n{STYLE}"}],
    }).encode()
    req = urllib.request.Request(
        "https://openrouter.ai/api/v1/chat/completions", data=body,
        headers={
            "Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/thejdubb02/t3-themes",
            "X-Title": "t3-themes art",
        },
    )
    with urllib.request.urlopen(req, timeout=180) as r:
        payload = json.load(r)
    msg = payload["choices"][0]["message"]
    for image in msg.get("images") or []:
        url = (image.get("image_url") or {}).get("url", "")
        if url.startswith("data:"):
            OUT.mkdir(parents=True, exist_ok=True)
            path = OUT / f"{name}.png"
            path.write_bytes(base64.b64decode(url.split(",", 1)[1]))
            return path, payload.get("usage", {})
    raise SystemExit(f"{name}: no image came back. {json.dumps(msg)[:300]}")


if __name__ == "__main__":
    wanted = sys.argv[1:] or list(SUBJECTS)
    for name in wanted:
        path, usage = generate(name, SUBJECTS[name])
        print(f"  {name:<11} {path.stat().st_size // 1024:>5} KB   {usage}")
