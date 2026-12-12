"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes one Yelp-style review, 199 characters at most, in the voice of
a single pack of instant noodles rating the person who keeps eating
it at 2am, to /output/entry.txt.
"""

import os

# Gate: /output/entry.txt must be 1-199 chars, one line, in the voice of
# a single pack of instant noodles. This entry is 145 characters.
ENTRY = "2/5 stars. Third packet this week, boiled at 2 a.m. in an unwashed mug — I gave him comfort, he gave me an assignment due at nine and zero sleep."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
