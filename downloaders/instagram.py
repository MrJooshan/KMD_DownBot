import instaloader
import os

from downloaders.base import BaseDownloader
from core.api import send_file
from utils.logger import info

class InstagramDownloader(BaseDownloader):
    name = "Instagram"

    def handle(self, chat_id, link):
        try:
            self.start(chat_id)

            shortcode = link.rstrip("/").split("/")[-1]
            target_dir = f"downloads/instagram_{shortcode}"

            L = instaloader.Instaloader(
                download_videos=True,
                download_video_thumbnails=False,
                save_metadata=False,
                quiet=True
            )

            post = instaloader.Post.from_shortcode(L.context, shortcode)
            L.download_post(post, target_dir)

            for file in os.listdir(target_dir):
                send_file(chat_id, os.path.join(target_dir, file))

            self.success(chat_id)

        except Exception as e:
            self.fail(chat_id, e)