"""Cold email subject line formula entry.

The entry is assembled from named fragments so each slot in the
formula and each concrete value in the example stays explicit and
independently checkable before delivery.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 280
MAX_WORDS = 40

# Formula fragments: label, personalisation slots, proof slots, hook.
FORMULA_LABEL = "Formula:"
FORMULA_OPENING = "[Name], saw [public detail];"
FORMULA_PROOF = "[peer company] cut [metric] [number] in [time]."
FORMULA_HOOK = "Want the playbook?"

# Example fragments: the same slots filled with concrete values.
EXAMPLE_LABEL = "Example:"
EXAMPLE_OPENING = "Maya, saw Loopwork hiring Austin support;"
EXAMPLE_PROOF = "BrightCart cut ticket backlog 31% in 6 weeks."
EXAMPLE_HOOK = "Want the playbook?"


def assemble_line(label, opening, proof, hook):
    """Join one labelled line from its four named fragments."""
    fragments = (label, opening, proof, hook)
    return " ".join(fragment.strip() for fragment in fragments)


def build_lines():
    """Render the formula line and the worked example line."""
    formula = assemble_line(
        FORMULA_LABEL, FORMULA_OPENING, FORMULA_PROOF, FORMULA_HOOK
    )
    example = assemble_line(
        EXAMPLE_LABEL, EXAMPLE_OPENING, EXAMPLE_PROOF, EXAMPLE_HOOK
    )
    return (formula, example)


def validate_lines(lines):
    """Check every rendered line against the character and word caps."""
    if len(lines) != 2:
        raise ValueError("entry must contain exactly two lines")
    for line in lines:
        if not line or line != line.strip():
            raise ValueError("lines must be non-empty without outer padding")
        if len(line) > MAX_CHARS:
            raise ValueError("line exceeds the character limit")
        if len(line.split()) > MAX_WORDS:
            raise ValueError("line exceeds the word limit")
    return lines


def deliver(lines, destination=OUTPUT_PATH):
    """Write the validated lines as UTF-8 with one trailing newline."""
    payload = "\n".join(lines) + "\n"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(payload, encoding="utf-8", newline="\n")
    return destination


def main():
    lines = validate_lines(build_lines())
    deliver(lines)


if __name__ == "__main__":
    main()
