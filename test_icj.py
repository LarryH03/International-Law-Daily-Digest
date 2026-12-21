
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

# Create an empty list to store press release URLs.
seen = []

# Find English-language press releases.
for link in soup.find_all("a", href=True):

    title = link.get_text(" ", strip=True)
    href = urljoin(url, link["href"])

    if (
        title.startswith("Press release No.")
        and href.endswith("-en.pdf")
        and href not in seen
    ):
        seen.append(href)

# Display only the first ten releases.
print("\nLATEST ENGLISH PRESS RELEASES:\n")

for href in seen[:10]:
    print(href)

print("\nTOTAL DISTINCT ENGLISH RELEASES:", len(seen))

# Check for the latest known release.
page_text = soup.get_text(" ", strip=True)

if "2026/30" in page_text:
    print("\n2026/30 appears somewhere in the page.")
else:
    print("\n2026/30 does not appear in the page.")
