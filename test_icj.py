
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import re
import io
from pypdf import PdfReader

url = "https://www.icj-cij.org/press-releases"

response = requests.get(url, timeout=20)
soup = BeautifulSoup(response.text, "html.parser")

releases = []

for link in soup.find_all("a", href=True):

    title = link.get_text(" ", strip=True)
    href = urljoin(url, link["href"])

    if (
        title.startswith("Press release No.")
        and href.endswith("-en.pdf")
        and href not in releases
    ):
        releases.append(href)

print("LATEST ICJ PRESS RELEASES\n")

for href in releases[:3]:

    print("PDF:", href)

    pdf_response = requests.get(href, timeout=20)
    reader = PdfReader(io.BytesIO(pdf_response.content))

    text = reader.pages[0].extract_text()

    print("EXTRACTED TEXT:")
    print(text[:1000])
    print("=" * 60)

