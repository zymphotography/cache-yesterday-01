"""Three-word production outage alert, draft.

Form: exactly three words of alert, then a brief parenthetical reason,
all inside 140 characters. The joke I want: the cache is serving stale
content so faithfully that yesterday is effectively back in production.
"""

ALERT = "Yesterday Is Live"
REASON = "the cache is serving old pages again"


def main() -> None:
    line = f"{ALERT} ({REASON})"
    print(line)


if __name__ == "__main__":
    main()
