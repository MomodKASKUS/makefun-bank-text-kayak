import os
from pathlib import Path

ENTRY = (
    "2:07 AM: You bought a kayak. You live on the fourth floor, own no car, "
    "and fear water. We have frozen the paddle, not the card."
)


def validate(text: str) -> str:
    assert "\n" not in text, "bank text must be one line"
    assert len(text) < 180, f"text is {len(text)} chars, must be under 180"
    return text


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
