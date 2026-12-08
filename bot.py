import os
import json
import requests
from bs4 import BeautifulSoup

TOKEN = "9035132340:AAHML5fG1akStFJsjdhQ0L3k2yn-WljrxhQ"
CHAT_ID = "8994555338"

KEYWORDS = ["rtx", "rx ", "видеокарт", "ryzen", "core i", "процессор", "ddr4", "ddr5", "ssd", "материнск", "блок питания", "монитор"]

def send_tg(text):
    api_host = "api.telegram.org"
    url = f"https://{api_host}/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": text, "disable_web_page_preview": False})

def main():
    seen_file = "seen.json"
    if os.path.exists(seen_file):
        with open(seen_file, "r") as f:
            seen = set(json.load(f))
    else:
        seen = set()

    site_host = "www.pepper.ru"
    url = f"https://{site_host}/rss/tag/komplektuyushchie-dlya-pk"
    headers = {"User-Agent": "Mozilla/5.0"}
    resp = requests.get(url, headers=headers, timeout=15)
    soup = BeautifulSoup(resp.content, "xml")

    for item in soup.find_all("item")[:15]:
        title = item.title.text.strip()
        link = item.link.text.strip()
        
        if link not in seen:
            if any(word in title.lower() for word in KEYWORDS):
                send_tg(f"🔥 Выгодное железо:\n\n{title}\n\n👉 {link}")
                seen.add(link)

    with open(seen_file, "w") as f:
        json.dump(list(seen)[-100:], f)

if __name__ == "__main__":
    main()
