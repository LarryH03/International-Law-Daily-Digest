
import json
import feedparser
from pathlib import Path

# Locate our configuration file
CONFIG_FILE = Path(__file__).parent / "sources.json"


def load_sources():
    """Read our list of RSS sources from sources.json."""
    with open(CONFIG_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data["sources"]


def fetch_feed(source):
    """Retrieve entries from a single RSS feed."""
    print(f"\nChecking: {source['name']}")

    feed = feedparser.parse(source["url"])

    if feed.bozo:
        print("Warning: There may be an issue reading this feed.")

    for entry in feed.entries[:5]:
        title = entry.get("title", "Untitled")
        link = entry.get("link", "No link available")
        published = entry.get("published", "Date unavailable")

        print(f"\nTitle: {title}")
        print(f"Published: {published}")
        print(f"Link: {link}")


def main():
    sources = load_sources()

    for source in sources:
        fetch_feed(source)


if __name__ == "__main__":
    main()
