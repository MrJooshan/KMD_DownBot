from core.api import send_message
from services.downloader_service import DownloadService
from utils.validators import is_valid_link
from utils.limiter import check_limit
from database.admin import is_banned
from config import MAX_DAILY_DOWNLOAD, ADMINS

from messages import user as user_msg
from messages import admin as admin_msg
from keyboards.admin import admin_keyboard

from database.models import connect
from database.stats import total_downloads
from database.admin import ban_user, unban_user
from services.cleaner_service import clean_downloads


# ✅ دانلود سرویس (Queue + Worker)
download_service = DownloadService()


def handle_admin(chat_id, user_id, text):
    """
    Handle admin-only commands
    """
    if user_id not in ADMINS:
        return False

    # Admin panel
    if text == "/admin":
        send_message(chat_id, admin_msg.PANEL, admin_keyboard())
        return True

    # Stats
    if text == "📊 آمار":
        conn = connect()
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM users")
        users = cur.fetchone()[0]
        conn.close()

        send_message(
            chat_id,
            admin_msg.STATS.format(
                users=users,
                downloads=total_downloads()
            )
        )
        return True

    # Manual cleanup
    if text == "🧹 پاکسازی فایل‌ها":
        clean_downloads()
        send_message(chat_id, "✅ پاکسازی انجام شد")
        return True

    # Ban user (format: 🚫 بن 123456789)
    if text.startswith("🚫 بن"):
        try:
            uid = int(text.split()[-1])
            ban_user(uid)
            send_message(chat_id, admin_msg.BAN_OK)
        except Exception:
            send_message(chat_id, "❌ فرمت دستور اشتباه است")
        return True

    # Unban user (format: ✅ آن‌بن 123456789)
    if text.startswith("✅ آن‌بن"):
        try:
            uid = int(text.split()[-1])
            unban_user(uid)
            send_message(chat_id, admin_msg.UNBAN_OK)
        except Exception:
            send_message(chat_id, "❌ فرمت دستور اشتباه است")
        return True

    return False


def handle(chat_id, user_id, text):
    """
    Main dispatcher for user messages
    """

    # 1️⃣ Admin commands first
    if handle_admin(chat_id, user_id, text):
        return

    # 2️⃣ Ban check
    if is_banned(user_id):
        send_message(chat_id, "🚫 شما توسط ادمین مسدود شده‌اید")
        return

    # 3️⃣ Help
    if text == "ℹ️ راهنما":
        send_message(chat_id, user_msg.HELP)
        return

    # 4️⃣ Validate link
    if not is_valid_link(text):
        send_message(chat_id, user_msg.INVALID)
        return

    # 5️⃣ Daily limit
    if not check_limit(user_id, MAX_DAILY_DOWNLOAD):
        send_message(chat_id, user_msg.LIMIT)
        return

    # 6️⃣ Add to queue
    send_message(chat_id, user_msg.WAIT)
    download_service.add_task(chat_id, text)