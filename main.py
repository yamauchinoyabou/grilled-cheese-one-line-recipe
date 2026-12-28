from pathlib import Path

ENTRY_LINE = (
    "Press grated Parmesan into Duke's mayo on thick sourdough crusts, fill "
    "with Tillamook cheddar and Gruyère, griddle 4 minutes a side on low "
    "under a lid, and eat over the sink; Nora got the plates."
)


def main() -> None:
    payload = ENTRY_LINE + "\n"
    try:
        Path("/output/entry.txt").write_text(payload, encoding="utf-8")
    except OSError:
        try:
            Path("entry.txt").write_text(payload, encoding="utf-8")
        except OSError:
            pass
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
