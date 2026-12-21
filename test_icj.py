
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from datetime import datetime

BASE_URL = "https://www.icj-cij.org"
ARCHIVE_URL = BASE_URL + "/press-releases"


def fetch_icj_releases():

    response = requests.get(
        ARCHIVE_URL,
        headers={"User-Agent": "InternationalLawDaily/1.0"},
        timeout=20
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    articles = []

    for entry in soup.find_all("div", class_="views-row"):

        number_link = entry.find(
            "a",
            string=lambda text: text and text.startswith("Press release No.")
        )

        if not number_link:
            continue

        pdf_link = entry.find(
            "a",
            href=lambda href: href and href.endswith("-en.pdf")
        )

        if not pdf_link:
            continue

        date_element = entry.find("time")

        title_element = entry.find(
            class_="views-field-field-document-long-title"
        )

        if not date_element or not title_element:
            continue

        title = title_element.get_text(" ", strip=True)
        published = date_element.get("datetime")
        link = urljoin(BASE_URL, pdf_link["href"])

        article = {
            "title": title,
            "link": link,
            "published": published,
            "source": "International Court of Justice",
            "category": "public_international_law"
        }

        articles.append(article)

    return articles


releases = fetch_icj_releases()

print("TOTAL ICJ RELEASES FOUND:", len(releases))

print("\nLATEST FIVE RELEASES:\n")

for article in releases[:5]:

    print("Title:", article["title"])
    print("Published:", article["published"])
    print("Link:", article["link"])
    print("-" * 60)
