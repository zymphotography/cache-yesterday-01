"""Three-word production outage alert, draft.

Form: exactly three words of alert, then a brief parenthetical reason,
all inside 140 characters. The joke I want: the cache is serving stale
content so faithfully that yesterday is effectively back in production.
"""

ALERT = "Yesterday Is Live"
# Sharper reason: the cache is not just stale, it is proud of it.
REASON = "the cache took its job too seriously"


def build_line() -> str:
    assert len(ALERT.split()) == 3, "alert must be exactly three words"
    line = f"{ALERT} ({REASON})"
    assert len(line) <= 140, "gate cap is 140 characters"
    return line


def main() -> None:
    line = build_line()
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
