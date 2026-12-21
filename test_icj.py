
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://www.icj-cij.org/press-releases"

response = requests.get(
    url,
    headers={"User-Agent": "InternationalLawDaily/1.0"},
    timeout=20
)

soup = BeautifulSoup(response.text, "html.parser")

print("PAGE TITLE:", soup.title.get_text(strip=True))

print("\nLATEST ENGLISH PRESS RELEASES:\n")
for href in list(seen)[:10]:
    print(href)

seen = set[]

for link in soup.find_all("a", href=True):

    title = link.get_text(" ", strip=True)
    href = urljoin(url, link["href"])

    if (
        title.startswith("Press release No.")
        and href.endswith("-en.pdf")
        and href not in seen
    ):
        seen.append(href)
        print(title)
        print(href)
        print("-" * 50)

print("\nTOTAL DISTINCT ENGLISH RELEASES:", len(seen))

print("\nCHECKING FOR PRESS RELEASE 2026/30:")

page_text = soup.get_text(" ", strip=True)

if "2026/30" in page_text:
    print("2026/30 appears somewhere in the page.")
else:
    print("2026/30 does not appear in the page.")

print("\nPAGINATION LINKS:\n")

for link in soup.find_all("a", href=True):
    href = link["href"]
    title = link.get_text(" ", strip=True)

    if "page=" in href or "pager" in str(link.get("class", [])):
        print(title, urljoin(url, href))
