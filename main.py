"""Write the umbrella's one-sentence excuse to /output/entry.txt."""

import os

ENTRY = (
    "I flipped inside out when that gust shoved us at the office puddle, "
    "because sprinting to your meeting waving a metal pole in a thunderstorm "
    "is just volunteering as a lightning rod, so you're welcome."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    text.encode("utf-8")  # gate requires UTF-8 text
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: a single terminal full stop and no other
    # sentence-ending punctuation anywhere in the text.
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    if sum(text.count(mark) for mark in ".!?") != 1:
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
