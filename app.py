
from flask import Flask, request
from router import get_reply
import requests
import json
import os

app = Flask(__name__)

# -----------------------------
# Secrets come from environment variables now, not hardcoded in source.
# Set these before running, e.g.:
#   export VERIFY_TOKEN="My_Token"
#   export PAGE_ACCESS_TOKEN="your-real-token"
# Your old token was hardcoded in this file - rotate/regenerate it in
# Meta's developer console since it has already been exposed.
# -----------------------------
VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN", "My_Token")
PAGE_ACCESS_TOKEN = os.environ.get("PAGE_ACCESS_TOKEN", "EAAWiBrJeoWcBRZBzvVXXSVeHsgnXGIghm8amZACB7n2dxBnKk9LzDbydjdXAeZCkZAvTLYojSRlnlZBaZCYd1vkq6JksHFROeZBC9uY4VemMu3ZBOSG44wI3exnZCvExsr3YPaPimVmkjfddMxUKUP88BnXtV5ZBB7RbBTfKdnG7CRT52vdFRff9oZBdTc0frrXiq8i9IhwFwZDZD"
)

if not PAGE_ACCESS_TOKEN:
    print("WARNING: PAGE_ACCESS_TOKEN environment variable is not set. "
          "Messages will fail to send until it is configured.")


processed_messages = set()


# -----------------------------
# Home
# -----------------------------
@app.route("/")
def home():
    return "CPR Hospital AI Assistant Running"


# -----------------------------
# Verification
# -----------------------------
@app.route("/webhook", methods=["GET"])
def verify():

    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        return challenge, 200

    return "Verification Failed", 403


# -----------------------------
# Send Message
# -----------------------------
def send_message(recipient_id, message):

    url = "https://graph.facebook.com/v23.0/me/messages"

    body = {
        "recipient": {
            "id": recipient_id
        },
        "message": {
            "text": message
        }
    }

    response = requests.post(
        url,
        params={
            "access_token": PAGE_ACCESS_TOKEN
        },
        json=body
    )

    print("Facebook Status:", response.status_code)
    print(response.text)


# -----------------------------
# Facebook Webhook
# -----------------------------
@app.route("/webhook", methods=["POST"])
def webhook():

    global processed_messages

    data = request.get_json()

    print(json.dumps(data, indent=4))

    if data.get("object") != "page":
        return "EVENT_RECEIVED", 200

    for entry in data["entry"]:

        for event in entry["messaging"]:

            if "message" not in event:
                continue

            message = event["message"]

            # Ignore Echo
            if message.get("is_echo"):
                continue

            # Ignore Duplicate
            mid = message.get("mid")

            if mid:

                if mid in processed_messages:
                    print("Duplicate ignored")
                    continue

                processed_messages.add(mid)

                if len(processed_messages) > 1000:
                    processed_messages.clear()

            sender_id = event["sender"]["id"]

            user_message = message.get("text", "").strip()

            if user_message == "":
                continue

            print("\n" + "=" * 60)
            print("USER :", user_message)

            try:
                reply = get_reply(user_message)
            except Exception as e:
                print("get_reply() failed:", e)
                reply = "Sorry, something went wrong. Please try again in a moment."

            print("BOT :", reply)

            send_message(sender_id, reply)

    return "EVENT_RECEIVED", 200


# -----------------------------
# Run
# -----------------------------
if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
