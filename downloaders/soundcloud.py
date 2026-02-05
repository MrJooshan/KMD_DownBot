import yt_dlp
import os

from downloaders.base import BaseDownloader
from core.api import send_file

class SoundCloudDownloader(BaseDownloader):
    name = "SoundCloud"

    def handle(self, chat_id, link):
        try:
            self.start(chat_id)

            out_dir = "downloads/soundcloud"
            os.makedirs(out_dir, exist_ok=True)

            opts = {
                "format": "bestaudio",
                "outtmpl": f"{out_dir}/%(title)s.%(ext)s"
            }

            with yt_dlp.YoutubeDL(opts) as ydl:
                ydl.download([link])

            for file in os.listdir(out_dir):
                send_file(chat_id, os.path.join(out_dir, file))

            self.success(chat_id)

        except Exception as e:
            self.fail(chat_id, e)