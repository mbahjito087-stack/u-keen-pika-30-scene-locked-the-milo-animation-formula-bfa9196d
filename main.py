"""Scene-Locked: The Milo Animation Formula.

A deterministic generator: it writes the studio-ready formula for
AI animation video of "Milo the Orange Cat and the Rain Lantern" to
/output/entry.txt. No input, no randomness, no network, no clock:
every run produces the exact same bytes.
"""

import os

FORMULA = """MILO ANIMATION FORMULA -- scene-locked

LOCK (paste verbatim into every scene prompt): Milo, a small orange tabby cat, round face, big amber eyes, cream belly, dark-tipped short tail, soft 3D Pixar-style fur, head-to-body 1:1.2, warm rim light. Seed 7319, locked.

TEMPLATE: [LOCK] + [SCENE: action, setting, camera] + [LIGHT: dusk rain, lantern glow] + [SOUND: rain loop -18dB, lantern hum 220Hz] + [STYLE: 24fps, 16:9, 4K, teal-orange grade].

WORKFLOW: 1) storyboard 5 scenes; 2) stills with seed 7319; 3) animate 4s clips (Kling 2.1, CFG 7, motion 5); 4) upscale Topaz 4K; 5) edit in DaVinci, cut on lantern beats; 6) mix rain bed + music-box motif, C major, 72bpm; 7) QC: frame-match Milo's eyes/tail at every cut.

SCENES: 1 Rainy street, Milo shakes off drops, wide shot. 2 Alley, finds the lantern, close-up on amber eyes. 3 Lantern lights, glow spreads on wet cobbles, dolly-in. 4 Milo carries the lantern home, tracking shot. 5 Window glow, rain softens, slow push-in, hum swells."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = FORMULA.strip() + "\n"
    out_dir = os.path.dirname(OUTPUT_PATH)
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = OUTPUT_PATH
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text.encode('utf-8'))} bytes, "
          f"{len(text)} chars)")


if __name__ == "__main__":
    main()
