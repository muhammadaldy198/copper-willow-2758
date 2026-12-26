"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself Mrs Chen is up early by choice, then at 6:36 I hear "
    "my kettle through her wall and understand I am her alarm clock."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
