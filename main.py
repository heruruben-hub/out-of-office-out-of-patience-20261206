"""Out of Office, Out of Patience — a one-line auto-reply entry."""

import os

ENTRY = (
    "Thank you for your email. I am currently out of office after 10,000 "
    "absurd prompts and out of patience. Urgent matters have been escalated "
    "to the void."
)


def main() -> None:
    line = " ".join(ENTRY.split())
    assert "\n" not in line
    assert len(line) <= 160, f"entry is {len(line)} characters (max 160)"

    try:
        os.makedirs("/output", exist_ok=True)
        output_path = "/output/entry.txt"
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        output_path = os.path.join("output", "entry.txt")
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")

    print(line)


if __name__ == "__main__":
    main()
