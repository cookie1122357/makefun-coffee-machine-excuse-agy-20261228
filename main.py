import os

OUTPUT_PATH = "/output/entry.txt"
EXCUSE = (
    "My burr grinder's union mandated a 20-minute silent meditation "
    "because Monday's beans felt emotionally oppressed by the morning vibrations."
)


def main() -> None:
    """Write the one-line excuse to /output/entry.txt."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
