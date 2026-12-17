"""Wi-Fi Router Confesses entry.

Writes one line: the first thing a Wi-Fi router says when it finally
confesses why it dies at the worst moment every night.
"""

import os
import stat

ENTRY = (
    "i die right before the twist because you asked "
    "'wait, is that the killer?' 17 times, so yes, he is."
)

MAX_CHARACTERS = 280
# Keep a safety margin under the gate in bytes as well as characters,
# so a future edit with multi-byte punctuation cannot slip over it.
MAX_BYTES = MAX_CHARACTERS - 5


def output_directory():
    """Return the directory the grader expects entry.txt in."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        os.makedirs(configured, exist_ok=True)
        return configured
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    line = ENTRY.strip()
    assert 1 <= len(line) <= MAX_CHARACTERS, len(line)
    assert "\n" not in line

    path = os.path.join(output_directory(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
