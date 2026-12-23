"""Write the Santal-inspired perfume formula for the competition."""

from pathlib import Path

DESTINATION = Path("/output/entry.txt")
TITLE = "Santal-inspired, 100g eau de parfum (18% concentrate):"
NOTES = (
    "TOP cardamom oil 0.6g, violet leaf absolute 0.2g, bergamot FCF 0.8g.",
    "HEART iris butter 1.2g, sandalwood oil 4.5g, cedarwood Atlas 2.0g, "
    "cypriol (papyrus) 0.5g.",
    "BASE ambroxan 1.0g, Iso E Super 4.0g, sandalwood synthetic (Javanol type) "
    "2.2g, leather accord 0.6g, clean musk 0.4g.",
)
DIRECTIONS = (
    "Concentrate 18g + perfumer's alcohol 82g = 100g.",
    "Weigh base-to-top into amber glass, swirl until clear, add alcohol, seal.",
    "Macerate dark and cool 4 weeks, shaking weekly; rest 48h, chill and "
    "paper-filter if cloudy.",
    "Patch test: dab inside elbow, wait 24h; stop if red or itchy, "
    "keep off broken skin and eyes, flammable.",
)


def render_entry() -> str:
    """Separate each section with one space and omit the final newline."""
    return " ".join((TITLE, *NOTES, *DIRECTIONS))


def write_entry(destination: Path) -> None:
    """Create the output directory and write the exact UTF-8 bytes."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(render_entry().encode("utf-8"))


if __name__ == "__main__":
    write_entry(DESTINATION)
