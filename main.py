import os

LINE = (
    "At 12:04 a.m. I had $1,860 and a personality; by lunch rent took "
    "$1,100, the wedding envelope $250, and the $74 shoes I called an "
    "investment are squeaking. I'm a receipt with pockets."
)


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length {len(text)} outside 1..200")
    text.encode("utf-8")
    return text


def main():
    text = validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
