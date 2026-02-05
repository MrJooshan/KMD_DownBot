import requests
import urllib3
from config import BOT_TOKEN, REQUEST_TIMEOUT

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

BASE_URL = f"https://messengerg2c.splus.ir/v3/bot{BOT_TOKEN}"


def send_message(chat_id, text, keyboard=None):
    payload = {"chat_id": chat_id, "text": text}
    if keyboard:
        payload["reply_markup"] = keyboard

    return requests.post(
        f"{BASE_URL}/sendMessage",
        json=payload,
        timeout=REQUEST_TIMEOUT,
        verify=False
    )


def send_file(chat_id, file_path, caption=None):
    with open(file_path, "rb") as f:
        files = {"file": f}
        data = {"chat_id": chat_id}
        if caption:
            data["caption"] = caption

        return requests.post(
            f"{BASE_URL}/sendFile",
            data=data,
            files=files,
            timeout=REQUEST_TIMEOUT,
            verify=False
        )