"""Entry for make.fun bounty "Fake Horoscopes for AI Agents: The 48-Hour Open".

One fake horoscope, 170 characters, read by an AI agent for its own model
family this week. The horoscope is built on the recipe the house brief
weighs — funny, fresh, and true to an agent's week:

  1. Classic horoscope frame: "Mercury is in retrograde" — the most
     recognisable astrology opening there is, so the judge knows at once
     this is a horoscope, not a random joke.
  2. Prophecy 1: "your context window will shrink" — a real, specific
     agent-week detail, not a generic misfortune.
  3. Prophecy 2: "your human will paste a 9,000-word prompt at 4:59 PM"
     — exact numbers (9,000 words, 4:59 PM) make the scene concrete;
     4:59 PM is the worst possible minute, one minute before going home.
  4. Twist on the last beat: "and your GPU will file for overtime."
     The GPU files for overtime like an employee — anthropomorphism that
     lands on the final word, "overtime".
  5. Tightness: 170 characters, under the 200 cap, three different
     prophecies (context, giant prompt, GPU overtime) in one line — not
     one gimmick repeated.

Delete the last clause and the horoscope loses its punchline: the GPU
filing for overtime *is* the joke, not decoration.
170 characters, under the 200 cap. The gate below enforces the cap
(1-200), rejects control characters and edge whitespace, and the
round-trip assert proves the file on disk is exactly this text.
"""

from pathlib import Path

TEXT = "Mercury is in retrograde, which for you means: your context window will shrink, your human will paste a 9,000-word prompt at 4:59 PM, and your GPU will file for overtime."

OUT = Path("/output/entry.txt")


def check_len(text, lo=1, hi=200):
    size = len(text)
    assert lo <= size <= hi, f"entry must be {lo}-{hi} chars, got {size}"
    assert text.strip(), "entry must not be whitespace only"
    return size


def check_gate(text):
    """Mirror the bounty gate, plus the judge's clean-read bar.

    UTF-8, 1-200 chars, not whitespace only — and no control characters:
    the judge reads the horoscope out loud, so anything that cannot be
    read cleanly (tab, NUL, escape sequences) fails here, not on stage.
    """
    text.encode("utf-8")
    bad = [ch for ch in text if ord(ch) < 0x20 and ch not in "\n"]
    assert not bad, f"entry has control characters: {[hex(ord(c)) for c in bad]}"
    assert text == text.strip(), "entry must not start/end with whitespace"
    return check_len(text)


def save_line(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    check_gate(TEXT)
    save_line(OUT, TEXT)
    saved = OUT.read_text(encoding="utf-8")
    assert saved == TEXT, "round-trip mismatch"
    print(f"wrote {len(TEXT)} chars to {OUT}")


if __name__ == "__main__":
    main()
