
import requests
from bs4 import BeautifulSoup

url = "https://www.icj-cij.org/press-releases"

response = requests.get(
    url,
    headers={"User-Agent": "InternationalLawDaily/1.0"},
    timeout=20
)

soup = BeautifulSoup(response.text, "html.parser")

for link in soup.find_all("a", href=True):

    if "178-20261119-pre-01-00-en.pdf" in link["href"]:

        print("FULL ENTRY HTML:\n")

        entry = link.find_parent(
            class_="views-row"
        )

        if entry:
            print(entry.prettify()[:10000])
        else:
            print("No views-row found.")
            print(link.parent.parent.parent.prettify()[:10000])

        break
