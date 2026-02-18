import os
import time
import requests

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def send(msg: str):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg}, timeout=30)

send("✅ Bot de teste no Railway iniciou!")

while True:
    send("🤖 Tô vivo no Railway (teste).")
    time.sleep(300)  # 5 minutos
