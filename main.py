import os

ENTRY = (
    "My neighbor's toddler hid my only left shoe in the rice cooker, "
    "then demanded a two-grape ransom to reveal it."
)
MAX_CHARS = 120


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry contains control characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds 120 characters")


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
