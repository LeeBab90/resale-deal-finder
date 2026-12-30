"""Gather deal announcements from configured public RSS feeds. Not resale verification."""
import datetime as dt
import json
import os
import re
from pathlib import Path
import feedparser
import requests

# Add public RSS feed URLs as a comma-separated GitHub Actions variable DEAL_FEEDS.
# Example: use an RSS URL supplied by a retailer or deal community.
FEEDS = [u.strip() for u in os.getenv("DEAL_FEEDS", "").split(",") if u.strip()]
KEYWORDS = {
    "Cards": ["pokemon", "pokémon", "trading card", "one piece tcg", "booster box", "elite trainer"],
    "Trainers": ["trainer", "sneaker", "nike", "adidas", "asics", "new balance", "jordan"],
    "Clothing": ["hoodie", "jacket", "coat", "tracksuit", "north face", "ralph lauren"],
    "Toys": ["lego", "hot wheels", "toy", "smyths", "hasbro", "mattel", "needoh"],
}

def category(title):
    s = title.lower()
    for name, terms in KEYWORDS.items():
        if any(term in s for term in terms):
            return name
    return None

def main():
    results = []
    seen = set()
    for url in FEEDS[:20]:
        if not url.startswith("https://"):
            continue
        try:
            response = requests.get(url, timeout=20, headers={"User-Agent": "ResaleDealFinder/1.0 (+personal deal research)"})
            response.raise_for_status()
            feed = feedparser.parse(response.content)
            for entry in feed.entries[:100]:
                title = str(entry.get("title", ""))[:240]
                link = str(entry.get("link", ""))
                cat = category(title)
                if not cat or not link.startswith("https://") or link in seen:
                    continue
                seen.add(link)
                match = re.search(r"(?:£|GBP\s*)(\d{1,5}(?:[.,]\d{1,2})?)", title, re.I)
                price = float(match.group(1).replace(",", ".")) if match else None
                results.append({"title": title, "category": cat, "source": str(feed.feed.get("title", "RSS deal feed"))[:100], "price_gbp": price, "url": link, "resale_verified": False})
        except (requests.RequestException, ValueError) as exc:
            print(f"Feed skipped: {type(exc).__name__}: {exc}")
    output = {"updated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "deals": results[:150], "note": "Advertised deals only; resale prices not verified."}
    Path(__file__).with_name("deals.json").write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")
    print(f"Wrote {len(output['deals'])} candidate deals")

if __name__ == "__main__":
    main()
