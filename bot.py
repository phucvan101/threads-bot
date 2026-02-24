import requests
import os
from bs4 import BeautifulSoup

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

SEARCH_URL = "https://www.threads.net/search?q=chụp%20kỉ%20yếu"

def get_links():
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    r = requests.get(SEARCH_URL, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")

    links = set()

    for a in soup.find_all("a", href=True):
        if "/post/" in a["href"]:
            links.add("https://www.threads.net" + a["href"])

    return list(links)[:10]


def send_telegram(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": message
    })


def main():
    links = get_links()

    if not links:
        send_telegram("Không tìm thấy bài viết mới về chụp kỉ yếu.")
        return

    message = "Bài viết về chụp kỉ yếu:\n\n"
    for link in links:
        message += f"{link}\n"

    send_telegram(message)


if __name__ == "__main__":
    main()