#!/usr/bin/env python3
"""Write the cold brew concentrate recipe entry text to /output/entry.txt."""

import os

ENTRY = (
    "Sift out bitter fines: 75g coarse coffee (raw-sugar size) + 450g cold "
    "water (1:6). Stir 10s, lid jar, fridge 14h. Paper-filter, never press. "
    "Dilute 1:1 (100g+100g water) over ice."
)


def main() -> None:
    os.umask(0o022)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
