"""AI video formula entry: a rerunnable recipe for Milo's lantern.

The formula is a list of labelled sections. Each section locks one
thing that usually drifts, so a rerun starts from the same Milo.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")
LIMIT = 1000

SECTIONS = [
    "FORMULA (rerun per scene). Prompt: '[Milo reference] + [action] + [place/lighting] + Pixar-style 3D, soft fur, big green eyes, blue knitted scarf, 9:16, 24fps, no text, no extra limbs.'",
    "Steps: 1 lock references, 2 make 4 takes, 3 pick best, 4 animate, 5 upscale, 6 add sound, 7 export.",
    "Tools/settings: image gen (seed 4217, 1080x1920); image-to-video (motion 5/10, camera locked, 5s); editor (24fps); upscaler (1080x1920).",
    "Character lock: one Milo sheet (front/side/expressions), same seed 4217, same reference every scene; never re-prompt his face.",
    "Sound lock: Milo's same warm meow, soft rain, gentle piano motif, -14 LUFS.",
    "Quality lock: 1080x1920, Pixar-style 3D, 24fps, no flicker or warped paws.",
    "Scene 1: Milo in rain, lantern unlit, ears drooping. Scene 2: lantern glows gold, sparkles rise, Milo smiles. Scene 3: friends share one umbrella, lanterns lit, warm ending.",
    "Carry-over: reuse seed, sheet, scarf colour, voice and piano motif every scene; change only action and lighting.",
]


def render_formula() -> str:
    """Join the sections into the judged text, one lock per line."""
    return "\n".join(SECTIONS)


def validate(text: str) -> None:
    """Check the formula covers every lock the brief demands."""
    assert len(text) <= LIMIT, f"formula is {len(text)} chars, limit {LIMIT}"
    assert text.isascii(), "formula must be ASCII"
    for needle in ("seed 4217", "Milo", "9:16", "24fps", "Scene 3", "Carry-over", "-14 LUFS", "blue knitted scarf", "green eyes"):
        assert needle in text, f"missing required element: {needle}"


def main() -> None:
    """Write the validated formula to the output file."""
    text = render_formula()
    validate(text)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="ascii")


if __name__ == "__main__":
    main()
