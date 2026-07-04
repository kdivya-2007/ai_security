import requests

BOT_TOKEN = "8837518885:AAGhc662L-MsuPaiTU7m-5MmUTpH9vq4mAo"
CHAT_ID = "7509878398"

def send_alert(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": message
    })
# print(response.status_code)
# print(response.text)