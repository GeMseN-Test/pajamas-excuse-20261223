import os

# Funniest One-Line Excuse for Wearing Pajamas All Day: one line, 200 max.
# Politeness-trap: a neighbour's plain 'morning' at 8:47 turns changing
# clothes into an admission that the pajamas were never an outfit, so
# the small courtesy keeps the excuse running for the rest of the day.
LINE = (
    "I meant to change at nine, but at 8:47 my neighbour saw me in "
    "these, said 'morning', and changing now would admit this was "
    "never an outfit."
)


def main():
    # Gate: UTF-8 text, 1-200 characters, exactly one line.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
