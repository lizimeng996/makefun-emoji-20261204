"""Write one melting-face emoji entry to /output/entry.txt."""

import os


# The entire entry is this single emoji.
EMOJI = "🫠"


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as file:
        file.write(EMOJI)


if __name__ == "__main__":
    main()
