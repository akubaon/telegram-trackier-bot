from flask import Flask, request
import requests
import os

app = Flask(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

def send_telegram_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": text,
        "parse_mode": "HTML"
    }
    requests.post(url, data=data)

@app.route('/')
def home():
    return "Bot is running!"

@app.route('/postback', methods=['GET'])
def postback():
    campaign = request.args.get("campaign")
    click_id = request.args.get("click_id")
    sub1 = request.args.get("sub1")
    sub2 = request.args.get("sub2")
    status = request.args.get("status")
    payout = request.args.get("payout")
    currency = request.args.get("currency")
    datetime = request.args.get("datetime")

    if status != "approved":
        return "Ignored", 200

    message = f"""
🔥 <b>APPROVED CONVERSION</b>

📌 Campaign: {campaign}
👤 Sub1: {sub1}
🎯 Sub2: {sub2}

💰 Payout: {payout} {currency}
🕒 Time: {datetime}
🆔 Click ID: {click_id}
    """

    send_telegram_message(message)
    return "OK", 200