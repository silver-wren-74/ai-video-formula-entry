#!/usr/bin/env python3
"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the formula to /output/entry.txt (UTF-8, 1-1000 chars).
Program/v1 entry: no network, no arguments, deterministic output.
"""

import os

ENTRY = (
    "FORMULA: lock character, sound, quality.\n"
    "[CHAR] Milo: orange tabby, white chest, big green eyes, blue knitted scarf. "
    "Ref Milo_ref.png; seed 48151623 fixed in EVERY scene; check frame 1 vs ref "
    "before rendering.\n"
    "[PROMPT] 'Pixar-style 3D, 9:16 1080x1920, 24fps, soft warm light, {scene}, "
    "Milo {action}, seed 48151623, --cref Milo_ref.png'.\n"
    "[TOOLS] Midjourney v6 stills -> Runway Gen-4 img2video, static camera, "
    "motion 3/10 -> ElevenLabs voice VX-7 -> CapCut assemble, LUT WarmGold.\n"
    "[SOUND] One voice per character: Milo VX-7 meow only. SFX: rain loop S1, "
    "chime S2-S3. Music: solo piano, swell S2, warm strings S3.\n"
    "[FLOW] 1 lock sheet+seed+ref+voice 2 still/scene 3 animate 4 voice+SFX+music "
    "5 grade+export.\n"
    "[SCENES] S1 (8s) Milo walks in rain, lantern dark, rain loop, slow push-in. "
    "S2 (8s) lantern glows gold, rain turns to sparkles, piano swells. "
    "S3 (8s) Milo shares umbrella, two friends join, meow+chime, strings rise.\n"
    "[CARRY] Same seed, ref, voice, LUT, 24fps in every scene."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
