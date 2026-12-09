
import json
import feedparser
from pathlib import Path

# Locate our configuration file
CONFIG_FILE = Path(__file__).parent / "sources.json"
SEEN_FILE = Path(__file__).parent / "seen_articles.json"


def load_sources():
    """Read our list of RSS sources from sources.json."""
    with open(CONFIG_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data["sources"]

def load_seen_articles():
    """Load the URLs of articles we have previously encountered."""
    with open(SEEN_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    return set(data["seen"])


def save_seen_articles(seen_articles):
    """Save our article URLs so we can recognise them next time."""
    data = {
        "seen": sorted(seen_articles)
    }

    with open(SEEN_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)

def fetch_feed(source, seen_articles):
    """Retrieve entries and identify which ones are new."""
    print(f"\nChecking: {source['name']}")

    feed = feedparser.parse(source["url"])

    if feed.bozo:
        print("Warning: There may be an issue reading this feed.")
        print(f"Technical detail: {feed.bozo_exception}")

    print(f"Feed entries retrieved: {len(feed.entries)}")
    print(f"HTTP status: {feed.get('status', 'Unavailable')}")

    new_articles = set()

    for entry in feed.entries[:5]:
        title = entry.get("title", "Untitled")
        link = entry.get("link", "No link available")
        published = entry.get("published", "Date unavailable")

        if link in seen_articles:
            status = "SEEN"
        else:
            status = "NEW"
            new_articles.add(link)

        print(f"\nTitle: {title}")
        print(f"Published: {published}")
        print(f"Link: {link}")

    return new_articles


def main():
    sources = load_sources()
    seen_articles = load_seen_articles()

    new_articles = set()

    for source in sources:
        new_articles.update(fetch_feed(source, seen_articles))

    seen_articles.update(new_articles)

    save_seen_articles(seen_articles)

    print(f"\nTotal new articles found: {len(new_articles)}")
    print(f"Total articles tracked: {len(seen_articles)}")


if __name__ == "__main__":
    main()
