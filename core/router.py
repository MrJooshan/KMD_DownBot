from downloaders.instagram import InstagramDownloader
from downloaders.youtube import YouTubeDownloader
from downloaders.spotify import SpotifyDownloader
from downloaders.soundcloud import SoundCloudDownloader

INST = InstagramDownloader()
YT = YouTubeDownloader()
SP = SpotifyDownloader()
SC = SoundCloudDownloader()

def route(chat_id, link):
    if "instagram.com" in link:
        INST.handle(chat_id, link)
    elif "youtube.com" in link or "youtu.be" in link:
        YT.handle(chat_id, link)
    elif "spotify.com" in link:
        SP.handle(chat_id, link)
    elif "soundcloud.com" in link:
        SC.handle(chat_id, link)
    else:
        raise ValueError("Unsupported link")