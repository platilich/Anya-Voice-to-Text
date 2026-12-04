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


        ydl_opts_video = {
            "format": f"bestvideo[height<={height}]+bestaudio/best[height<={height}]",
            "merge_output_format": "mp4",
            "outtmpl": os.path.join(BASE_DIR / TEMP_DIR, "%(title).50s.%(ext)s"),
            "restrictfilenames": True,
            "post_hooks": [lambda path: final_paths.append(path)],
        }

        type_processing = ydl_opts_video



        ydl_opts_audio = {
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
            type_processing = ydl_opts_audio


        with yt_dlp.YoutubeDL(type_processing) as ydl:
            info = ydl.extract_info(url, download=True)
            filepath = ydl.prepare_filename(info)



        if height == 'mp3':
            filepath = filepath.replace('.webm', '.mp3')


        logger.info(f'path: {filepath}')


        return str(filepath), info.get("width"), info.get("height")




    except yt_dlp.utils.DownloadError as e:
        return 'This quality is not available.'


    except Exception as e:
        logger.error(f'error during downloading video from external source: {e}')
        return 'error'