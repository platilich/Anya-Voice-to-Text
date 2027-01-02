from aiogram import F, Router
from aiogram.types import Message, FSInputFile, CallbackQuery

from logger import logger
from collections import defaultdict
import asyncio


from bot.utils.download_vm import download_external
from bot.keyboards.download import build_keyboard_rich
from bot.utils.cleanup import remove_temp_files
from bot_content.services import get_text_message
from bot_content.models.download import DownloadMediaContent
from bot.services.recognition import recognize
from bot.services.makePDF import make_text_in_html
from yt_dlp import gen_extractors, YoutubeDL



router = Router(name='url')
pending_urls = {}
user_locks = defaultdict(asyncio.Lock)




async def get_user_lock(user_id: int) -> asyncio.Lock:
    if user_id not in user_locks:
        user_locks[user_id] = asyncio.Lock() # --- add user into the list ---

    return user_locks[user_id]




async def is_explicitly_supported(url: str) -> bool:
    extractors = gen_extractors()

    return any(ie.IE_NAME != "generic" and ie.suitable(url) for ie in extractors)



def url_not_have_media(url: str) -> bool:
    YDL_OPTS = {
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "extract_flat": "in_playlist",
    }

    try:
        with YoutubeDL(YDL_OPTS) as ydl:
            info = ydl.extract_info(url, download=False)

    except Exception:
        return False

    if not info or info.get("_type") in ("playlist", "multi_video"):
        return False

    extractor = info.get("extractor_key") or info.get("extractor")
    if extractor == "Generic":
        return False

    return True


@router.message(F.text.startswith('https://'))
async def text_handler(message: Message):
    logger.info('received url')

    user_id = int(message.from_user.id)
    url = str(message.text)



    if not await is_explicitly_supported(url):
        await message.answer('Мы не поддерживаем скачивания с этого сайта')
        return


    if url_not_have_media(url):
        await message.answer('Медиа по этой ссылке не доступна')
        return


    async with user_locks[user_id]:
        pending_urls[user_id] = url


        rich_msg = await build_keyboard_rich()


        await message.answer_rich(
            rich_message=rich_msg
        )





@router.callback_query(F.data.startswith("selection_"))
async def quality_selected(callback: CallbackQuery):
    user_id = callback.from_user.id

    logger.info('got callback touch')

    await callback.answer()


    # --- getting texts ---
    data = await get_text_message(DownloadMediaContent)

    downloaded_content_text = data.downloaded_content_text
    quality_is_not_available_text = data.quality_is_not_available
    something_went_wrong_text = data.error_text


    # --- getting url from list ---
    url = pending_urls.pop(callback.from_user.id, None)
    height = callback.data.removeprefix("selection_").removesuffix("p")



    if height == 'make_notes':
        quality = 'mp3'

    else:
        quality = height




    logger.info(f'--- required url: {url} ---')
    logger.info(f'--- required quality: {quality} ---')
    logger.info(f'--- height: {height} ----')


    # --- sending a status of downloading ---
    await callback.message.delete() # --- removing the quality selection ---


    if height == 'make_notes':
        status = await callback.message.answer('🔄 Downloading video 0%\n\n⏹️ Recognizing text within content\n\n⏹️ Generating an attractive HTML page\n\n⏹️ Sending to user\n\n⏹️ Ready')


    else:
        status = await callback.message.answer('🔄 Downloading video 0%\n\n⏹️ Sending to user\n\n⏹️ Ready')



    path = None
    percent_downloading = 0

    try:
        # --- we send the download in a separate stream ---
        loop = asyncio.get_running_loop()
        queue = asyncio.Queue()

        download_task = asyncio.create_task(asyncio.to_thread(download_external, url, quality, loop, queue))


        while not download_task.done():
            try:
                percent = await asyncio.wait_for(queue.get(), timeout=1)

                if percent_downloading != percent:
                    try:
                        percent_downloading = percent

                        if height == 'make_notes':
                            await status.edit_text(f'🔄 Downloading video {percent}%\n\n⏹️ Recognizing text within content\n\n⏹️ Generating an attractive HTML page\n\n⏹️ Sending to user\n\n⏹️ Ready')


                        else:
                            await status.edit_text(f'🔄 Downloading video {percent}%\n\n⏹️ Sending to user\n\n⏹️ Ready')



                    except Exception as e:
                        logger.info(f'with user: {user_id} , error when attempting to edit a message: {e}')


            except asyncio.TimeoutError:
                pass


        path, video_width, video_height = await download_task


        if path == 'error':
            await status.edit_text(something_went_wrong_text, parse_mode='HTML')
            return


        if path == 'This quality is not available.':
            await status.edit_text(quality_is_not_available_text, parse_mode='HTML')
            return



        # --- if audio, send like audio ---
        if height == 'mp3':
            await status.edit_text(f'✅ Downloading video 100%\n\n🔄 Sending to user\n\n✅ Ready')

            await callback.message.answer_audio(FSInputFile(path))

            status = await status.edit_text('✅ Downloading video 100%\n\n✅ Sending to user\n\n✅ Ready')
            await status.delete()
            return


        if height == 'make_notes':
            await status.edit_text(text='✅ Downloading video 100%\n\n🔄 Recognizing text within content\n\n⏹️ Generating an attractive HTML page\n\n⏹️ Sending to user\n\n⏹️ Ready')
            text = await recognize(user_id, path)


            result = text[1]



            # === generating HTML page ===

            # --- updating status label ---
            await status.edit_text('✅ Downloading video 100%\n\n✅ Recognizing text within content\n\n🔄 Generating an attractive HTML page\n\n⏹️ Sending to user\n\n⏹️ Ready')

            # --- processing ---
            path = await make_text_in_html(user_id, result)

            # --- updating status label ---
            await status.edit_text('✅ Downloading video 100%\n\n✅ Recognizing text within content\n\n✅ Generating an attractive HTML page\n\n🔄 Sending to user\n\n⏹️ Ready')


            await callback.message.answer_document(FSInputFile(path))

            await status.edit_text('✅ Downloading video 100%\n\n✅ Recognizing text within content\n\n✅ Generating an attractive HTML page\n\n✅Sending to user\n\n✅ Ready')
            await status.delete()
            return




        # --- send like video ---
        if height == '2160' or height == '720' or height == 'auto':
            response = f'❤️ Quality {video_height}p'

            await callback.message.answer_video(
                FSInputFile(path),
                width=video_width,
                height=video_height,
                caption=response,
                parse_mode='HTML')


        await status.edit_text('✅ Downloading video 100%\n\n✅ Recognizing text within content\n\n✅ Generating an attractive HTML page\n\n✅ Sending to user\n\n✅ Ready')

        await status.delete()


    except Exception as e:
        await status.edit_text(something_went_wrong_text, parse_mode='HTML')
        logger.error(e)


    finally:
        if path is not None:
            remove_temp_files([path])