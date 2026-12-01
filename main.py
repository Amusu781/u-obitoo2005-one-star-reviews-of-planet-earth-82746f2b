import os

ENTRY = "One star. Bought Earth for the beaches; sand in my shoes, sunburn in twenty minutes, and a seagull stole my lunch. Would return it, but no box fits a planet."

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main():
    assert 1 <= len(ENTRY) <= 159, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be blank"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
