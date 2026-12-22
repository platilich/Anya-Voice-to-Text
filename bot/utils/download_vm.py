from pathlib import Path
import os
import yt_dlp
from logger import logger


BASE_DIR = Path(__file__).resolve().parent.parent.parent


TEMP_DIR = "temp"
os.makedirs(BASE_DIR / TEMP_DIR, exist_ok=True)



async def get_video_size_mb(url: str):
    opts = {"quiet": True, "no_warnings": True, "skip_download": True}

    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=False)

    size = info.get("filesize") or info.get("filesize_approx")
    return round(size / (1024 * 1024), 2) if size is not None else None



def auto_config(height):
    final_paths = []

    for_video = {
        "format": f"bestvideo[height<={height}]+bestaudio/best[height<={height}]",
        "merge_output_format": "mp4",
        "outtmpl": os.path.join(BASE_DIR / TEMP_DIR, "%(title).50s.%(ext)s"),
        "restrictfilenames": True,
        "post_hooks": [lambda path: final_paths.append(path)],
    }

    for_audio = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(BASE_DIR / TEMP_DIR, "%(title).50s.%(ext)s"),
        "restrictfilenames": True,
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "0",  # лучшее VBR-качество при конвертации в MP3
        }],
    }

    if height == 'mp3':
        return for_audio


    return for_video


def download_external(url, height):
    try:
        configuration = auto_config(height)

        with yt_dlp.YoutubeDL(configuration) as ydl:
            info = ydl.extract_info(url, download=True)
            filepath = ydl.prepare_filename(info)

            if height == "mp3":
                filepath = Path(filepath).with_suffix(".mp3")


        logger.info(f'path: {filepath}')


        return str(filepath), info.get("width"), info.get("height")



    except yt_dlp.utils.DownloadError as e:
        logger.error(f'problem with yt_dlp: {e}')
        return 'This quality is not available.', None, None


    except Exception as e:
        logger.error(f'error during downloading video from external source: {e}')
        return 'error', None, None