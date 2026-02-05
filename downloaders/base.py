from core.api import send_message
from utils.logger import info, error

class BaseDownloader:
    name = "base"

    def start(self, chat_id):
        send_message(chat_id, f"⏳ شروع دانلود از {self.name}...")

    def success(self, chat_id):
        send_message(chat_id, "✅ دانلود با موفقیت انجام شد")

    def fail(self, chat_id, err):
        error(f"{self.name} ERROR: {err}")
        send_message(chat_id, "❌ خطا در دانلود، دوباره تلاش کن")

    def handle(self, chat_id, link):
        raise NotImplementedError