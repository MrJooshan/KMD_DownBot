import re


PLATFORMS = [
    "instagram.com",
    "youtu.be",
    "youtube.com",
    "spotify.com",
    "soundcloud.com"
]


def is_valid_link(text: str) -> bool:
    """
    Check if user message contains a supported platform link
    """
    if not text:
        return False

    text = text.strip().lower()

    if not text.startswith("http"):
        return False

    return any(p in text for p in PLATFORMS)