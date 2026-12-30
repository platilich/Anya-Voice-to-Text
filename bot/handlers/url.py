from aiogram import F, Router
from aiogram.types import Message, FSInputFile, CallbackQuery, LinkPreviewOptions

from logger import logger
from collections import defaultdict
import asyncio
import html

from bot.middlewares.filters import check_user
from bot.utils.download_vm import download_external
from bot.keyboards.download import create_keyboard_choice
from bot.utils.cleanup import remove_temp_files
from bot_content.services import get_text_message
from bot_content.models.download import DownloadMediaContent
from bot.services.recognition import recognize
from users.models import user_dont_added_link_in_bio
from bot.services.makePDF import make_text_in_html



router = Router(name='url')
pending_urls = {}
user_locks = defaultdict(asyncio.Lock)



async def get_user_lock(user_id: int) -> asyncio.Lock:
    if user_id not in user_locks:
        user_locks[user_id] = asyncio.Lock() # --- add user into the list ---

    return user_locks[user_id]



@router.message(F.text.startswith('https://'))
async def text_handler(message: Message):
    logger.info('received url')

    user_id = int(message.from_user.id)
    url = str(message.text)


    pending_urls[user_id] = url


    if await check_user(message=message) == 'spammer':
        logger.info(f'the user has been marked as spam: {user_id}. Handler text (startswitch https)')
        return



    keyboard = await create_keyboard_choice()


    await message.answer(
        text=f'<a href="{url}">Link accepted\nselect the quality below 👇</a>',
        parse_mode='HTML',
        link_preview_options=LinkPreviewOptions(
            is_disabled=False,
            prefer_large_media=True,
            show_above_text=False,
        ),
        reply_markup=keyboard
    )





@router.callback_query(F.data.startswith("selection_"))
async def quality_selected(callback: CallbackQuery):
    user_id = callback.from_user.id

    user = await callback.bot.get_chat(chat_id=user_id)
    logger.info(f'=== user data: {user} ===')
    with open('file.txt', 'w+') as file:
        file.write(str(user))
        file.close()


    bio = user.bio

    logger.info('got callback touch')

    await callback.answer()



    if await user_dont_added_link_in_bio(user_id, bio):
        await callback.answer('Please add your personal link to profile to continue recognising voice message')
        return


    # --- getting texts ---
    data = await get_text_message(DownloadMediaContent)

    downloading_text = data.downloading_content_text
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
    status = await callback.message.answer(downloading_text, parse_mode='HTML')


    path = None

    try:
        # --- we send the download in a separate stream ---
        loop = asyncio.get_running_loop()
        queue = asyncio.Queue()

        download_task = asyncio.create_task(asyncio.to_thread(download_external, url, quality, loop, queue))


        while not download_task.done():
            try:
                percent = await asyncio.wait_for(queue.get(), timeout=1)

                try:
                    await status.edit_text(f"<b>Downloading:</b> {percent}%", parse_mode='HTML')

                except:
                    pass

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
            await callback.message.answer_audio(FSInputFile(path))


        if height == 'make_notes':
            await status.edit_text(text='<b>Recognizing text within content</b>', parse_mode='HTML')
            text = await recognize(user_id, path)

            logger.info(text)

            result = text[1]

            await status.edit_text(text='<b>Generating an attractive HTML page</b>', parse_mode='HTML')
            path = await make_text_in_html(result)


            await status.edit_text(text='<b>Sending</b>', parse_mode='HTML')
            await callback.message.answer_document(FSInputFile(path))



        # --- send like video ---
        else:
            response = downloaded_content_text.replace('{height}', height)

            await callback.message.answer_video(
                FSInputFile(path),
                width=video_width,
                height=video_height,
                caption=response,
                parse_mode='HTML')



        await status.delete()



    except Exception as e:
        await status.edit_text(something_went_wrong_text, parse_mode='HTML')
        logger.error(e)


    finally:
        if path is not None:
            remove_temp_files([path])