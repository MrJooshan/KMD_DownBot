import subprocess
import os

from downloaders.base import BaseDownloader
from core.api import send_file

class SpotifyDownloader(BaseDownloader):
    name = "Spotify"

    def handle(self, chat_id, link):
        try:
            self.start(chat_id)

            out_dir = "downloads/spotify"
            os.makedirs(out_dir, exist_ok=True)

            subprocess.run(
                ["spotdl", link, "--output", out_dir],
                check=True
            )

            for file in os.listdir(out_dir):
                if file.endswith(".mp3"):
                    send_file(chat_id, os.path.join(out_dir, file))

            self.success(chat_id)

        except Exception as e:
            self.fail(chat_id, e)