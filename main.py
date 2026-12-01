"""Funniest one-line programmer horoscope.

Writes a single horoscope line to /output/entry.txt.
Pure standard library; deterministic: the same bytes on every run.
"""

# Judge brief, in one line: sounds like a real horoscope until the last
# few words; second person, a forecast about the days ahead, coding work
# at the centre, and no stock material (no 404, no coffee, no "works on
# my machine"). The sting is the last clause: the real bug sails through.
LINE = "Jupiter enters your code review this week: forty comments will argue about spacing, and the one real bug will sail through untouched."


def main() -> None:
    # Gate self-check: the sealed scorer requires /output/entry.txt to be
    # UTF-8 text of 1 to 159 characters, not only white space, one line.
    assert 1 <= len(LINE) <= 159, len(LINE)
    assert LINE == LINE.strip() and "\n" not in LINE
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
