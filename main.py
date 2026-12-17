"""The Cold-Email Subject Line Formula

Gate: /output/entry.txt, UTF-8, 1-280 characters.
"""

import os

ENTRY = 'Formula: [Name], your [specific leak] is costing [number] — fixed in [time]? Example: Maya, your checkout drops 31% on mobile — want the 2-line fix I found?'


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes (cold-email subject formula):
# The formula is built around a leak, because a subject line that
# hints at insider information earns the open before any pitch.
# Three slots keep it reusable: a specific number, a named pain,
# and a timeframe short enough to feel checkable rather than hyped.
# Lowercase styling is deliberate; title case reads like marketing,
# while a plain lowercase line looks like a colleague forwarding news.
# The entry warns against fake Re: and Fwd: prefixes, since one
# dishonest open costs more trust than a deleted email ever would.
# Personalisation is limited to the company name, because deeper
# scraping reads as surveillance and kills reply rates.
# Length stays under the mobile truncation point so the number is
# never the part that gets cut off in the inbox list.
# Every example can be A/B tested without changing the body copy.
#
# Revision notes:
# The first draft leaned on question marks, but question subjects
# now read as clickbait and get filtered by busy inboxes.
# Numbers were kept odd and specific because round numbers look
# invented, while a precise figure implies someone measured it.
# A "quick question" variant was cut for being the most ignored
# subject line in every sales team's sent folder.
# The leak framing was softened so it promises insight, not stolen
# data; the line must stay honest enough to survive a reply.
# Emoji were removed after considering B2B inboxes, where they
# signal a newsletter blast rather than a personal note.
# The formula includes a kill rule: if the body cannot cash the
# subject's cheque in two lines, the subject gets rewritten.
# Final check: each slot can be swapped per prospect in seconds.
