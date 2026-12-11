"""Write a dog's review of Dan as a cheese-filled squeaky toy foiled by clogs."""

import os
from pathlib import Path


def main():
    line = "★★★★☆ Living with Dan: squeaky toy with cheese inside. Paw on his bare foot at the red grater: squeak, cheese. One star off for the kitchen clogs."
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(line + "\n", encoding="utf-8", newline="\n")
    written = output_path.read_text(encoding="utf-8")
    assert written == line + "\n"
    assert written.splitlines() == [line]
    assert 1 <= len(written) <= 199
    assert written.strip()


if __name__ == "__main__":
    main()
