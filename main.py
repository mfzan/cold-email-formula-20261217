"""Noticed Detail, Number, Yes-or-No — writes the entry text to /output/entry.txt."""
import os

ENTRY = 'Formula: [specific detail you noticed] + [number they care about] — [yes/no question]? Example: saw your 14-day trial has no onboarding email — want the 3-line version that lifted replies 22%?'


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
