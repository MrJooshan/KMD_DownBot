import os
import time
from utils.logger import info

MAX_FILE_AGE = 60 * 60  # 1 hour

def clean_downloads(base_dir="downloads"):
    now = time.time()
    removed = 0

    for root, dirs, files in os.walk(base_dir):
        for file in files:
            path = os.path.join(root, file)
            if now - os.path.getmtime(path) > MAX_FILE_AGE:
                os.remove(path)
                removed += 1

    if removed:
        info(f"Cleaner removed {removed} files")