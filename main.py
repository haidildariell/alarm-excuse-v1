"""Alarm clock excuse entry: writes one funny line to /output/entry.txt."""

import os

LINE = (
    "I counted nine sighs, one tear on my speaker grille, and a 2:58 AM "
    "cheese slice, and decided you don't need a wake-up call, you need a "
    "witness; I'm a blinking colon."
)


MAX_CHARS = 200


def render():
    """Return the entry text, guaranteed to fit the contest limit."""
    text = LINE.strip()
    if len(text) > MAX_CHARS:
        text = text[:MAX_CHARS].rstrip()
    return text + "\n"


def main():
    targets = ["/output/entry.txt", "entry.txt"]
    for path in targets:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(render())
            print(f"wrote {len(LINE)} chars to {path}")
            return
        except OSError as error:
            print(f"could not write {path}: {error}")
    print(LINE)


if __name__ == "__main__":
    main()
