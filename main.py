import os

ENTRY_FILENAME = "entry.txt"

ENTRY_TEXT = (
    "In Blörkstad, expect 14 millimetres of sideways rain, a 90 percent "
    "chance of regret, and one lost umbrella per household by noon."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
