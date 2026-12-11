import os

ENTRY = (
    "★★★★☆ Chef eats standing up, drops one chicken nugget 'by accident' "
    "every single night, and calls my 3 a.m. feud with the fridge hum a personality. "
    "Docked one star: the vacuum knows my name."
)


def main():
    assert 1 <= len(ENTRY) <= 199 and ENTRY.strip(), "entry must be 1-199 non-whitespace chars"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
