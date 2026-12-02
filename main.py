"""Write the funniest one-line programmer horoscope to entry.txt.

Deterministic: the same bytes are written on every run.
"""

import os

LINE = (
    "Venus enters your code review this week: a teammate will approve "
    "your pull request in minutes, and you will spend all day wondering "
    "what they missed."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
