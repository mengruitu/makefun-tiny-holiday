import os
from pathlib import Path


ENTRY = (
    "The Last Crumb Parade — Perch your last crumb on a teaspoon. "
    "Hum a march as you circle the plate. Eat the guest of honor."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
