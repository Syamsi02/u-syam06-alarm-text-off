"""The 5 A.M. Alarm Clock Text-Off — one line from your alarm clock."""

import os

TEXT = (
    "It's 5 a.m. You set me during your 'new me' phase last night. "
    "I'm just the messenger — please don't throw the messenger."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
