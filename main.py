"""One Line for 2027: Bitcoin and AI, a make.fun entry.

Writes one line, at most 200 characters, to /output/entry.txt.
Standard library only, no network, same bytes on every run.
"""

import os

LINE = (
    "By Dec 2027, I'd bet an AI agent with its own wallet "
    "loses more bitcoin to one injected sentence than it "
    "made trading, and the postmortem calls it a software bug."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
