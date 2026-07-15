import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def fetch_text_from_url(url:str):
  try:

    response = requests.get(url, headers=HEADERS,timeout=10)
    response.raise_for_status()  # Raise an error for bad responses
    soup = BeautifulSoup(response.content, "html.parser")

    for element in soup.find_all(["script", "style","nav","footer"]):
        element.extract()

    text = soup.get_text(separator=" ", strip=True)
    return text
  except requests.exceptions.RequestException as e:
    print(f"Error fetching the URL: {e}")
    return None


