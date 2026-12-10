"""
# Entry validated: output is 1-500 chars, one letter, deterministic.
Entrypoint that writes a specific reflective crypto letter to the designated output file.
"""

import os
from pathlib import Path

LETTER = "Dear me in five years, remember chasing LUNA all the way down to one dollar, thinking you were buying the dip of a lifetime while staring at your phone in the dark bathroom? It cost you two thousand dollars and taught you that a falling knife does not care about your average entry price. Now I respect market structure and never catch falling tokens. Stay humble out there, — me."


def main() -> None:
    content = LETTER + "\n"

    # Validation per rules
    if not (1 <= len(content) <= 500 and content.strip() and content.count("\n") == 1):
        raise ValueError("Content failed validation checks.")

    output_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    primary_dir = Path(output_dir_env)
    primary_dir.mkdir(parents=True, exist_ok=True)
    primary_path = primary_dir / "entry.txt"

    primary_path.write_text(content, encoding="utf-8")
    print(f"{primary_path}\n{len(content)}")

    # Best effort secondary write to /output if different
    if primary_dir.resolve() != Path("/output").resolve():
        try:
            secondary_dir = Path("/output")
            secondary_dir.mkdir(parents=True, exist_ok=True)
            (secondary_dir / "entry.txt").write_text(content, encoding="utf-8")
        except Exception:
            pass


if __name__ == "__main__":
    main()
