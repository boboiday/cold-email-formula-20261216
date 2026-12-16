"""Write the cold email formula entry to /output/entry.txt."""

import os

ENTRY = """Fill once, reuse everywhere: [First name] [Company] [Trigger: recent change/news] [Pain: costly problem] [Product] [Result: outcome + timeframe] [Peer: similar company] [Your name]

Subject (pick one):
1. [Company] + [Trigger]?
2. Saw [Trigger] at [Company]
3. Quick idea after [Trigger]
4. [First name], one fix for [Pain]

Hi [First name],

Saw [Trigger] at [Company] — congrats. Teams at that stage usually hit [Pain] fast, and it quietly eats time every week.

[Product] helps teams like [Peer] fix that: [Peer] got [Result] without adding headcount or changing how they already work.

Worth a look? Reply "send" and I'll share a 2-minute breakdown of exactly how [Peer] did it — no call needed.

Thanks,
[Your name]

Follow-up (day 3):
Subject: Re: [Company] + [Trigger]?
Hi [First name] — floating this up. Want me to send the 2-minute [Peer] breakdown, or is [Pain] not a priority right now? Either reply helps. — [Your name]
"""


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
