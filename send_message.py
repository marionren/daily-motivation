import anthropic
import requests
import os
import sys
from datetime import datetime

# ── Config ──────────────────────────────────────────────────────────────────
ANTHROPIC_API_KEY = os.environ["ANTHROPIC_API_KEY"]
TELEGRAM_BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
TELEGRAM_CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]
SYSTEM_PROMPT = os.environ["ALIGNMENT_SYSTEM_PROMPT"]

USER_PROMPT = f"Today is {datetime.now().strftime('%A, %B %d')}. Write the morning alignment message."

# ── Generate message ──────────────────────────────────────────────────────────
def generate_message():
    client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
    message = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=400,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": USER_PROMPT}]
    )
    return message.content[0].text.strip()

# ── Send to Telegram ──────────────────────────────────────────────────────────
def send_telegram(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": text,
        "parse_mode": "HTML"
    }
    response = requests.post(url, json=payload)
    if not response.ok:
        print(f"Telegram error: {response.status_code} {response.text}")
        sys.exit(1)
    print("Message sent.")

# ── Run ───────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    msg = generate_message()
    print("--- Generated message ---")
    print(msg)
    print("-------------------------")
    send_telegram(msg)
