from datetime import datetime
from colorama import Fore, Style

def _log(level, msg, color):
    t = datetime.now().strftime("%H:%M:%S")
    print(color + f"[{level}] {t} | {msg}" + Style.RESET_ALL)

def info(msg):
    _log("INFO", msg, Fore.GREEN)

def error(msg):
    _log("ERROR", msg, Fore.RED)