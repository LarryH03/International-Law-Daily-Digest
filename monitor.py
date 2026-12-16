
import json
import os
import smtplib
import feedparser

from pathlib import Path
from datetime import datetime, timezone
from email.message import EmailMessage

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
        print(f"Feed warning: {feed.boso_exception}")

    print(f"Feed entries retrieved: {len(feed.entries)}")
    
    if feed.get("status", 200) >= 400 or not feed.entries:
        print("Source unavailable or returned no entries.")
        return [], source["name"]

    new_articles = []

    for entry in feed.entries[:5]:
        title = entry.get("title", "Untitled")
        link = entry.get("link")
        published = entry.get(
            "published",
            entry.get("updated", "Date unavailable")
        )

        if not link:
            continue
        
        if link in seen_articles:
            print(f"[SEEN] {title}")
            continue
    
        print(f"[NEW] {title}")

        article = {
            "title": title,
            "link": link,
            "published": published,
            "source": source["name"],
            "category": source.get("category","other")
        }

        new_articles.append(article)

    return new_articles, None

def create_digest(articles, source_errors):
    """Turn collected articles into a readable email."""

    today = datetime.now(timezone.utc).strftime("%d %B %Y")

    message = EmailMessage()
    message["Subject"] = f"International Law Daily | {today}"

    if not articles:
        body = (
            f"INTERNATIONAL LAW DAILY\n"
            f"{today}\n\n"
            "No new developments were identified in the monitored "
            "feeds today.\n"
        )
    else:
        body = (
            f"INTERNATIONAL LAW DAILY\n"
            f"{today}\n\n"
            f"{len(articles)} new developments identified.\n\n"
        )

    category_names = {
        "international_criminal_law": "INTERNATIONAL CRIMINAL LAW",
        "human_rights": "INTERNATIONAL HUMAN RIGHTS LAW",
        "international_humanitarian_law": "INTERNATIONAL HUMANITARIAN LAW",
        "public_international_law": "PUBLIC INTERNATIONAL LAW",
        "domestic_criminal_law": "DOMESTIC CRIMINAL LAW"
    }

    grouped_articles = {}

    for articles in articles:
        category = article["category"]

        if category not in grouped_articles:
            grouped_articles[category] = []

        grouped_articles[category].append(article)

    for category, category_articles in grouped_articles.items():

        heading = category_names.get(
            category,
            category.replace("_", " ").upper()
        )

        body += f"\n{'=' * 45}\n{heading}\n{'=' * 45}\n"

        for article in category_articles:
            body += (
                f"\n{article['title']}\n"
                f"Source: {article['source']}\n"
                f"Published: {article['published']}\n"
                f"Read more: {article['link']}\n"
            )

    if source_errors:
        body += "\n\nSOURCE WARNINGS\n"

        for source in source_errors:
            body += f"- Could not retrieve entries from {source}.\n"

    body += "\n\nInternational Law Daily"

    message.set_content(body)

    return message

def send_digest(message):
    """Send the digest through Gmail."""

    email_address = os.environ["EMAIL_ADDRESS"]
    app_password = os.environ["EMAIL_APP_PASSWORD"]
    recipient = os.environ["RECIPIENT_EMAIL"]

    message["From"] = email_address
    message["To"] = recipient

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(email_address, app_password)
        server.send_message(message)

    print(f"Digest successfully sent to {recipient}")


def main():

    sources = load_sources()
    seen_articles = load_seen_articles()

    new_articles = []
    source_errors = []
    collected_links = set()

    for source in sources:

        articles, error = fetch_feed(source, seen_articles)

        if error:
            source_errors.append(error)

        for article in articles:
            if article["link"] not in collected_links:
                new_articles.append(article)
                collected_links.add(article["link"])

    print(f"\nTotal new articles: {len(new_articles)}")

    digest = create_digest(new_articles, source_errors)

    # Send the email before updating the tracking file.
    send_digest(digest)

    # Only record articles after successful email sending.
    seen_articles.update(collected_links)
    save_seen_articles(seen_articles)

    print(f"Total articles tracked: {len(seen_articles)}")


if __name__ == "__main__":
    main()


