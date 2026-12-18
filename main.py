"""Write the cat's out-of-office auto-reply to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

LINE = (
    "Out of office until my human's back. "
    "Jen, if this is you with more beach photos: "
    "you flew to Portugal to lie in a giant litter box. We have one at home."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
