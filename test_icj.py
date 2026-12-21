
import requests

url = "https://www.icj-cij.org/sites/default/files/case-related/178/178-20261119-pre-01-00-en.pdf"

response = requests.get(
    url,
    headers={
        "User-Agent": "Mozilla/5.0",
        "Accept": "application/pdf,*/*"
    },
    timeout=20
)

print("Status:", response.status_code)
print("Final URL:", response.url)
print("Content type:", response.headers.get("Content-Type"))
print("Content length:", len(response.content))
print("First 100 bytes:")
print(response.content[:100])
