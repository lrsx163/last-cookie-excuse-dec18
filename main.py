"""Write the one-line last-cookie excuse entry."""

ENTRY = "I ate it before Dad could save it for 'Santa' — Dad, in his robe, at 2 a.m."


def main() -> None:
    assert 1 <= len(ENTRY) <= 120
    assert ENTRY.strip()
    import os

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
