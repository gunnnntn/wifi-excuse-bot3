"""Write the router's one-line excuse to entry.txt."""

import os

LINE = (
    "That blinking light was my panic signal: your smart fridge was "
    "streaming soup recipes in 4K, and I refuse to die for broth."
)


def main():
    assert len(LINE) <= 200
    assert "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
