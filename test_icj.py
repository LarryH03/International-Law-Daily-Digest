
import requests
from bs4 import BeautifulSoup

url = "https://www.icj-cij.org/press-releases"

response = requests.get(
    url,
    headers={"User-Agent": "InternationalLawDaily/1.0"},
    timeout=20
)

soup = BeautifulSoup(response.text, "html.parser")

print("PAGE TITLE:", soup.title.get_text(strip=True))
print("\nPOTENTIAL PRESS RELEASE LINKS:\n")

count = 0

for link in soup.find_all("a", href=True):

    title = link.get_text(" ", strip=True)
    href = link["href"]

    if "/press-releases/" in href and title:
        print(title)
        print("https://www.icj-cij.org" + href)
        print("-" * 50)

        count += 1

    if count >= 15:
        break

print(f"\nTotal links displayed: {count}")
