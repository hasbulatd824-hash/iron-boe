import os
import json
import requests
from bs4 import BeautifulSoup

TOKEN = "9035132340:AAHML5fG1akStFJsjdhQ0L3k2yn-WljrxhQ"
CHAT_ID = "8994555338"

def send_tg(text):
    host = "api.telegram.org"
    url = f"https://{host}/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": text})

def main():
    seen_file = "seen.json"
    if os.path.exists(seen_file):
        with open(seen_file, "r") as f:
            seen = set(json.load(f))
    else:
        seen = set()

    if not seen:
        send_tg("✅ Бот на связи! Проверяю свежие цены и скидки на железо...")

    feeds = [
        "https://" + "https://ixbt.com",
        "https://" + "3dnews.ru/news/rss/",
        "https://" + "overclockers.ru/rss/all.rss"
    ]

    headers = {"User-Agent": "Mozilla/5.0"}
    sent_count = 0

    for feed_url in feeds:
        try:
            resp = requests.get(feed_url, headers=headers, timeout=15)
            soup = BeautifulSoup(resp.content, "xml")
            for item in soup.find_all("item")[:20]:
                title = item.title.text.strip()
                link = item.link.text.strip()
                if link not in seen:
                    t_low = title.lower()
                    has_iron = any(w in t_low for w in ["rtx", "rx ", "ryzen", "core", "ssd", "ddr", "видеокарт", "процессор", "монитор", "ноутбук"])
                    has_price = any(w in t_low for w in ["скидк", "подешевел", "цен", "руб", "выгодн", "распродаж", "дешев"])
                    if has_iron and has_price:
                        send_tg(f"🔥 Выгодное предложение:\n\n{title}\n\n👉 {link}")
                        seen.add(link)
                        sent_count += 1
                        if sent_count >= 5:
                            break
        except Exception:
            continue

    with open(seen_file, "w") as f:
        json.dump(list(seen)[-200:], f)

if __name__ == "__main__":
    main()

