from pathlib import Path
import os
import yt_dlp
from logger import logger



BASE_DIR = Path(__file__).resolve().parent.parent.parent


TEMP_DIR = "temp"
os.makedirs(BASE_DIR / TEMP_DIR, exist_ok=True)



def download_external(url, height):
    try:
        logger.info(url)
        logger.info(height)

        final_paths = []

        ydl_opts = {
            "format": f"bestvideo[height<={height}]+bestaudio/best[height<={height}]",
            "merge_output_format": "mp4",
            "outtmpl": os.path.join(BASE_DIR / TEMP_DIR, "%(title).50s.%(ext)s"),
            "restrictfilenames": True,
            "post_hooks": [lambda path: final_paths.append(path)],
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filepath = ydl.prepare_filename(info)


        logger.info(f'path: {filepath}')
        return filepath


    except yt_dlp.utils.DownloadError as e:
        return 'This quality is not available.'


    except Exception as e:
        logger.error(f'error during downloading video from external source: {e}')
        return 'error'