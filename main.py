"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Writes exactly three practical steps for rescuing the edible top layer
of freshly cooked rice whose bottom has burnt, to /output/entry.txt.
"""

from pathlib import Path

STEPS = (
    "Turn off heat, lid on, rest pot on wet towel 5 minutes; never stir "
    "or scrape.",
    "Spoon only pale top rice into a clean bowl, stopping above crust; "
    "leave speckled grains.",
    "Fork thin 2 minutes to vent burnt odor, add 1 tsp warm water, cover "
    "5 minutes, tender, not mushy.",
)

OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    """Validate the entry and return the numbered three-step text."""
    if len(STEPS) != 3:
        raise ValueError(f"expected exactly 3 steps, got {len(STEPS)}")
    for step in STEPS:
        if not step.strip():
            raise ValueError("steps must not be empty")
        if "\n" in step:
            raise ValueError("each step must stay on one line")
    text = "\n".join(
        f"{number}. {step}" for number, step in enumerate(STEPS, start=1)
    ) + "\n"
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    return text


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
