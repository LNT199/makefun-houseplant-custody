import os

ENTRY = (
    "Three years after Emma moved out, she still waters me every Thursday. "
    "She took the cat, the good sofa, and apparently custody of me; "
    "you kept the empty watering can."
)


def write_entry():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


def main():
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
