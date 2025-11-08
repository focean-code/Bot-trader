from telethon import TelegramClient, events
import requests

# =======================
# CONFIGURATION
# =======================
API_ID = 30905742
API_HASH = "97d5db98307e11434ffc79838cdf23a8"
SESSION_NAME = "signal_session"

# Your Zapier Webhook URL
ZAPIER_WEBHOOK = "https://hooks.zapier.com/hooks/catch/25287888/use87z8/"

# Telegram groups you want to monitor
ALLOWED_CHATS = [
    "GARRY'S SIGNALS",
    "D.T.I | DAY TRADING INSTITUTION",
    "Dream Signals - Free Group",
    "Kameel Rover M5",
    "TOXIC GOLD HUNTER",
    "Bot_Test"
]

# =======================
# TELETHON CLIENT
# =======================
client = TelegramClient(SESSION_NAME, API_ID, API_HASH)

@client.on(events.NewMessage)
async def handler(event):
    chat = await event.get_chat()
    chat_title = getattr(chat, 'title', '')

    # Only forward messages from allowed chats
    if chat_title not in ALLOWED_CHATS:
        return

    try:
        text = event.message.message
        if not text:
            return

        sender = await event.get_sender()
        payload = {
            "message": text,
            "chat_title": chat_title,
            "from_user": getattr(sender, 'username', '') or f"{getattr(sender, 'first_name', '')} {getattr(sender, 'last_name', '')}"
        }

        response = requests.post(ZAPIER_WEBHOOK, json=payload)
        if response.status_code == 200:
            print(f"Forwarded: {text[:50]}...")
        else:
            print(f"Error {response.status_code}: {response.text}")

    except Exception as e:
        print("Forwarding error:", e)

print("Telethon Signal Forwarder running...")
client.start()
client.run_until_disconnected()
