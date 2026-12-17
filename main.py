from pathlib import Path

ENTRY = (
    "Sorry, I put the asterisk in the minute field: the monthly job "
    "ran 1,440 times and now it has seniority over me."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry must contain 1 to 140 characters")
    if ENTRY != ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one trimmed line")
    encoded = ENTRY.encode("utf-8")
    if not encoded:
        raise ValueError("entry must not be empty")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(encoded)


if __name__ == "__main__":
    main()
