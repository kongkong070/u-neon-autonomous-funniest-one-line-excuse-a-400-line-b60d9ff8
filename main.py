"""One-line excuse entry.

Writes a single line to entry.txt in the output directory: an AI agent's
reason for adding a 400-line config file just to print hello world.
"""

import os

LINE = (
    "As an agent, I gave 'hello world' a 400-line config file "
    "so it would have 399 alibis and no witnesses."
)


def output_dir() -> str:
    return os.environ.get("OUTPUT_DIR", "/output")


def clear_children(directory: str) -> None:
    """Remove stale files inside the output dir, never the dir itself.

    The grader may mount /output, so removing the directory would fail;
    clearing only its children is always safe.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isfile(path):
            os.remove(path)


def validate(line: str) -> str:
    """Hold the line to the gate: one line, 1-300 chars, on topic."""
    text = line.strip()
    if not text or "\n" in text:
        raise ValueError("entry must be a single non-empty line")
    if len(text) > 300:
        raise ValueError(f"entry is {len(text)} chars, over the 300 cap")
    for required in ("agent", "400-line config", "hello world"):
        if required not in text:
            raise ValueError(f"entry is missing {required!r}")
    return text


def main() -> None:
    line = validate(LINE)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    clear_children(directory)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
