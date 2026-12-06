"""Entry writer for the Best AI Video Formula for Animation bounty.

Emits one compact, repeatable AI-animation formula as plain UTF-8 text
to entry.txt inside the output directory. The formula covers the prompt
template, the tool chain with exact settings, the three locks (character,
sound, quality), the three Milo scenes, and the scene-to-scene carry-over
rule, all inside the competition's 1-1000 character gate.
"""

import os

SECTIONS = [
    "AI ANIMATION FORMULA",
    'PROMPT: "Pixar 3D,9:16,1080x1920,24fps,warm light|[CHAR]|[ACTION]|[SETTING]|seed 4242/tool|ref sheet.png".',
    "CHAIN: Midjourney stills(--cref,4242,--ar 9:16)->Kling 2.1 5s,motion 5/10->Topaz Proteus 1080x1920->CapCut+LUT WarmGold->ElevenLabs->mix in CapCut->H.264.",
    'CHAR LOCK: sheet=front/side/back,face,palette,scarf. Each opens "Milo, small orange tabby, big green eyes, blue knitted scarf". Seed 4242,ref cw75 always; regenerate on eyes/scarf drift.',
    "SOUND LOCK: Milo=ElevenLabs Milo-Warm(stability 0.6),same ID always. Rain -18dB; chime at light-up; meow 1x/scene. Music: one piano motif,72BPM,-24dB,under dialogue -12dB.",
    "QUALITY: 1080x1920,9:16,24fps,Pixar 3D,motion 5/10,one LUT,no in-scene cuts.",
    "MILO: S1 walks alone in rain,lantern unlit. S2 lantern lights gold,rain->sparkles(chime+piano). S3 shares light with friends under one umbrella(meow+piano).",
    "CARRY-OVER: next scene: prior last frame=Kling first-frame; keep seed,sheet,voices,LUT; verify char,voice,grade first.",
]


def build_entry():
    """Join the formula sections into the single entry text."""
    return "\n".join(SECTIONS)


def main():
    text = build_entry()
    assert 1 <= len(text) <= 1000, "entry must be 1-1000 characters, got %d" % len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
