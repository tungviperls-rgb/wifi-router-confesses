"""One Line: Your Wi-Fi Router Finally Confesses (v2).

Prints the confession line to stdout and writes it to entry.txt in
MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

ENTRY = (
    "i quit at 3 a.m. because you let your fridge, doorbell, and "
    "toothbrush update at once. i chose peace."
)

GATE = 280


def main() -> None:
    chars = len(ENTRY)
    size = len(ENTRY.encode("utf-8"))
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert chars <= GATE, f"character gate exceeded: {chars} > {GATE}"
    assert size <= GATE, f"byte gate exceeded: {size} > {GATE}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
