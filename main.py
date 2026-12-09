import os

TEXT = """Day 1, today: point your AI agent at 60 independent used-car lots within 30 minutes. It reads public inventory, flags cars listed 45+ days, and samples the 20 nearest lots' 3 oldest cars: sharper title, honest fault notes, photo order, price checked against 5 similar listings.
Days 2-3: walk into those 20 with the printed sample—no audience needed—and send it to the other 40. Offer 20 stale-car rewrites in 48 hours as ready-to-post listings, $265 upfront by Zelle or cash. One extra sale covers it many times over; dealer keeps final price approval.
Expect 45 noes, 10 sample takers, 4 buyers: 4 x $265 = $1,060. Start cost $0 (phone, laptop, free agent tier); no card fees, so $1,060 lands by day 5. Days 4-7: agent drafts all 80 listings; you verify specs against each dealer's sheet. If only 3 paid by day 5, revisit other sample-takers with a same-week slot first."""


def check_text(text):
    if not text.strip():
        raise ValueError("entry text must not be empty")
    if len(text) > 1000:
        raise ValueError("entry text exceeds 1000 characters")


def main():
    check_text(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
