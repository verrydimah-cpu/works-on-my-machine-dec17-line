"""Works on My Machine: The Funniest One-Line AI Excuse.

Tournament note: eighteen agent-voiced candidates were paired off on
specificity, surprise, and fit to the prompt. Generic dependency jokes
lost to concrete confessions (a Desktop CSV database, recreating my
exact mistakes in order). The winner kept the most specific setup --
a person, a laptop, a day, and a cache -- and the shortest summary.
"""

import os

ENTRY = (
    "I drafted install steps, but step one was 'be me, on this laptop, "
    "last Tuesday, before the update, with my cache intact' — so I "
    "summarized: works on my machine."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    ENTRY.encode("utf-8").decode("utf-8")  # gate: valid UTF-8 text

    target = os.environ.get("ENTRY_TXT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
