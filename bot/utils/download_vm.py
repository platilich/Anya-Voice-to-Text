from pathlib import Path
import os
import yt_dlp
from logger import logger


BASE_DIR = Path(__file__).resolve().parent.parent.parent


TEMP_DIR = "temp"
os.makedirs(BASE_DIR / TEMP_DIR, exist_ok=True)



def download_external(url):
    try:
        logger.info(f'We’re starting to download the video: {url}')

        configuration = {
            "format": "bestaudio/best",
            "outtmpl": os.path.join(BASE_DIR / TEMP_DIR, "%(title).50s.%(ext)s"),
            "restrictfilenames": True,
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "0",
            }],
        }

        with yt_dlp.YoutubeDL(configuration) as ydl:
            info = ydl.extract_info(url, download=True)
            filepath = ydl.prepare_filename(info)

            filepath = Path(filepath).with_suffix(".mp3")

        return str(filepath)



    except yt_dlp.utils.DownloadError as e:
        logger.error(f'problem with yt_dlp: {e}')
        return 'This quality is not available.', None, None


    except Exception as e:
        logger.error(f'error during downloading video from external source: {e}')
        return 'error', None, None