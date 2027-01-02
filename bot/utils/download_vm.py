from pathlib import Path
import os
import yt_dlp
from logger import logger


BASE_DIR = Path(__file__).resolve().parent.parent.parent


TEMP_DIR = "temp"
os.makedirs(BASE_DIR / TEMP_DIR, exist_ok=True)



def auto_config(height, progress):
    final_paths = []

    for_video = {
        "format": (
            f"bestvideo[height<={height}]+bestaudio/"
            f"best[height<={height}]/"
            "bestvideo+bestaudio/best"
        ),
        'cookiefile': 'cookiefile.txt',
        "merge_output_format": "mp4",
        "outtmpl": os.path.join(BASE_DIR / TEMP_DIR, "%(title).50s.%(ext)s"),
        "restrictfilenames": True,
        "post_hooks": [lambda path: final_paths.append(path)],
        "progress_hooks": [progress],
    }

    for_video_auto = {
        "format": "bestvideo*+bestaudio/best",
        'cookiefile': 'cookiefile.txt',
        "merge_output_format": "mp4",
        "outtmpl": os.path.join(BASE_DIR / TEMP_DIR, "%(title).50s.%(ext)s"),
        "restrictfilenames": True,
        "post_hooks": [lambda path: final_paths.append(path)],
        "progress_hooks": [progress],
    }

    for_audio = {
        "format": "bestaudio/best",
        'cookiefile': 'cookiefile.txt',
        "outtmpl": os.path.join(BASE_DIR / TEMP_DIR, "%(title).50s.%(ext)s"),
        "restrictfilenames": True,
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "0",  # лучшее VBR-качество при конвертации в MP3
        }],
        "progress_hooks": [progress]
    }


    if height == 'mp3':
        return for_audio


    if height == 'auto':
        return for_video_auto


    return for_video




def download_external(url, height, loop, queue):
    try:
        # --- функцию progress вызывает сама библиотека yt-dlp, и словарь data тоже автоматический, в нем содержится информация о загрузки ---
        def progress(data):
            if data["status"] != "downloading":
                return

            progress_info = {
                "percent": data.get("_percent_str", "").strip(),
                "eta": data.get("_eta_str", "").strip() or "неизвестно",
            }


            percent = progress_info['percent'].replace('%', '')
            rounded_percent = round(float(percent))




            # Функция скачивания работает в отдельном потоке,
            # поэтому передаём обновление в asyncio через event loop.
            loop.call_soon_threadsafe(queue.put_nowait, rounded_percent)

        configuration = auto_config(height, progress)


        with yt_dlp.YoutubeDL(configuration) as ydl:
            info = ydl.extract_info(url, download=True)
            filepath = ydl.prepare_filename(info)

            if height == "mp3":
                filepath = Path(filepath).with_suffix(".mp3")




        logger.info(f'path: {filepath}')

        return filepath, info.get("width"), info.get("height")



    except yt_dlp.utils.DownloadError as e:
        logger.error(f'problem with yt_dlp: {e}')
        return 'This quality is not available.', None, None


    except Exception as e:
        logger.error(f'error during downloading video from external source: {e}')
        return 'error', None, None