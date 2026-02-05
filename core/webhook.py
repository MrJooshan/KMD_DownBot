from core.dispatcher import handle

def handle_webhook(update: dict):
    if "message" not in update:
        return

    message = update["message"]
    chat_id = message.get("chat_id")
    text = message.get("text", "")

    handle(chat_id, text)