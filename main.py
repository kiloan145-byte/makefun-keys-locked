# Your Keys Locked Themselves Inside - One-Sentence Excuse
import os

ENTRY = "You left me in your coat through three loads of laundry, Dan, so I locked myself inside with your wedding ring — tell Maya the dryer ate it."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
