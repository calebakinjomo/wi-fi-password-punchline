"""Wi-Fi Password Punchline Sprint — one-line comedy entry.

Writes a single Wi-Fi-password joke to /output/entry.txt.
"""

import os

LINE = "The most guarded secret in this house is the Wi-Fi password \u2014 taped to a sticky note under the router."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
