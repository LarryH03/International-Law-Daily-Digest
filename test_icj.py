
import requests

url = "https://www.icj-cij.org/press-releases"

response = requests.get(
    url,
    headers={"User-Agent": "InternationalLawDaily/1.0"},
    timeout=20
)

print("Status:", response.status_code)
print("Content type:", response.headers.get("Content-Type"))
print("Page length:", len(response.text))
print("Page title:", response.text[:500])
