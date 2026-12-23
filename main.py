"""Your Houseplant Writes Your Performance Review — one-line entry."""

# The houseplant kept receipts, and most of them say "sorry".
ENTRY = "Watered 14 times, 11 of them apologetically. Verdict: well-meaning, chronically absent, retain but monitor."


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert len(ENTRY.split()) <= 25, "entry must stay within the 25-word limit"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
