import os

LINE = (
    "Payday I was a bank. By Saturday I'm a museum: one $50 bill you won't break, "
    "three loyalty cards, and the receipt from dinner where you paid for everyone "
    "to prove you're fine."
)


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
