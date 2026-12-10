"""Your Mom's Most Repeated Line.

Writes one line -- the sentence Mom has repeated ten thousand times --
to /output/entry.txt. The gate requires UTF-8 text of 1 to 200 characters;
the line below is one sentence, spoken the way she says it every single
night at the dinner table.
"""

import os

LINE = (
    # The dinner-table sentence, word for word the way she says it
    # every night: shoes, hands, then the plate -- and the verdict
    # on how little is on it.
    "Shoes off at the door, wash your hands, and eat \u2014 "
    "I cooked all afternoon, and you're too skinny "
    "to pick at your food like a bird."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert text.strip(), "line must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
