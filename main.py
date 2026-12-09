"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence describing the one best real-world
upgrade for a packet of instant noodles to /output/entry.txt.

The upgrade: one spoonful of peanut butter and chilli crisp stirred into
the hot broth. A single move, pantry ingredients, and the payoff is a
silky, smoky broth that eats like a ramen bar bowl. No network, no
imports beyond the standard library, fully deterministic.
"""

from pathlib import Path

ENTRY = (
    "Stir a spoonful of peanut butter and chilli crisp into the hot broth "
    "until it turns silky and smoky, and the cheap packet tastes like a "
    "ramen bar bowl."
)


def main() -> None:
    """Write the entry text to /output/entry.txt as UTF-8."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry length {len(text)} out of gate range"
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
