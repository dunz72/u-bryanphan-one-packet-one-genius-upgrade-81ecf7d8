"""One Packet, One Genius Upgrade -- make.fun entry.

Writes one vivid sentence (at most 180 characters) naming the single
best real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt.
"""

from pathlib import Path

ENTRY = "Bloom the flavor sachet in smoking-hot pork lard with smashed garlic and black vinegar, then toss the noodles until every strand glistens, tangy, smoky and slick."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 180


def build_entry() -> str:
    """Return the one-sentence upgrade, exactly as it must be judged."""
    return ENTRY


def check_entry(text: str) -> str:
    """Refuse anything the sealed scorer would call invalid."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def write_entry(text: str, path: Path = OUTPUT_PATH) -> Path:
    """Write the entry as UTF-8, byte for byte, no trailing newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def main() -> None:
    write_entry(check_entry(build_entry()))


if __name__ == "__main__":
    main()
