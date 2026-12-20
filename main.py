import os

# One-line out-of-office auto-reply (v2): a camping scene beyond signal,
# a named accomplice who knows exactly where the sender is, and a bribe
# of two custard creams as the closing beat. 160 characters, ASCII only.
LINE = (
    "Out of office until Monday. I am camping beyond signal and email, "
    "and Mark knows exactly where I am but has been bribed with two "
    "custard creams not to tell you."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
