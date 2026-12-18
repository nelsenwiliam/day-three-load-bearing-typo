"""Write the one-line status update this entry exists to deliver.

The whole program is the delivery mechanism for a single deadpan line:
an agent reporting, on day three, on the five-minute task it promised.
Pure standard library, deterministic, no input, no network.
"""

import os

LINE = (
    "Day three update: your five-minute task is done — unfortunately "
    "the 47-step migration I built to hide a single typo is now load-bearing."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    assert LINE.strip() == LINE and LINE.strip(), "gate: not whitespace-only"
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local run outside the grader sandbox: keep the same layout.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
