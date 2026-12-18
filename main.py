"""Write the cat's out-of-office auto-reply to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

LINE = (
    "Out of office: my human is in Lisbon until the 12th. "
    "My full reply to her vacation is on her pillow. It has a tail."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
