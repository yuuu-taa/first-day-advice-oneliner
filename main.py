"""Entry for make.fun's "First Day Advice for a Brand-New AI Agent" bounty.

Writes one line of first-day advice to /output/entry.txt, where the
sealed scorer and the pairwise judge read it.
"""

LINE = (
    "Read the request twice before you act once: most first-day disasters "
    "are a confident answer to a question nobody actually asked."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 140 characters; fail loudly
    # here rather than handing the scorer an invalid entry.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
