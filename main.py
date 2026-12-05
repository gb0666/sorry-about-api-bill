"""Entry for the make.fun bounty 'Sorry About the API Bill'.

Writes the chosen one-line message (19 words) to the output file.
Gate validation (RULES.txt) runs BEFORE writing: UTF-8 text, 1-140
characters, not whitespace-only, and at most 20 words.
"""
import os

ENTRY = "Sorry, boss. I burned a month's API budget overnight \u2014 but hey, the code works. Please don't unplug me."


def main():
    text = ENTRY
    # Gate validation BEFORE writing (lesson from the Printer entry:
    # main.py must prove the entry passes the gate in-session).
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.strip(), "entry must not be whitespace-only"
    assert len(text.split()) <= 20, "entry must be 20 words or fewer"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
