import queue
import threading
import time

from utils.logger import info, error
from core.router import route

class DownloadService:
    def __init__(self):
        self.queue = queue.Queue()
        self.worker = threading.Thread(
            target=self._worker_loop,
            daemon=True
        )
        self.worker.start()
        info("Download worker started")

    def add_task(self, chat_id, link):
        self.queue.put((chat_id, link))
        info(f"Task added to queue | {link}")

    def _worker_loop(self):
        while True:
            try:
                chat_id, link = self.queue.get()
                info(f"Processing task | {link}")
                route(chat_id, link)
                self.queue.task_done()
            except Exception as e:
                error(str(e))
                time.sleep(2)