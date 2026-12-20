"""make.fun one line entry: what the fridge grumbles at 2 am."""

import os

LINE = "There is a container in the back with no date on it and a smell that has started making decisions for the both of us."
MAX_CHARS = 139


def main() -> None:
    """Write the fridge complaint to entry.txt and echo it to stdout."""
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"entry line exceeds {MAX_CHARS} characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
