"""Write one morning lie, in a single sentence, to the output file."""

ENTRY = (
    "I promise myself I will eat breakfast sitting down today, "
    "then eat toast over the sink while hunting for one clean "
    "sock with the other foot still bare."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    from pathlib import Path

    target = Path("/output/entry.txt")
    if not target.parent.exists():
        target = Path("entry.txt")
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
