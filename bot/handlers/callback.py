from aiogram import Router, F
from aiogram.types import CallbackQuery, FSInputFile

from bot_content.models import DeleteAccountContent, get_texts, DownloadMediaContent
from users.models import delete_account

from bot.services.cutback import make_text_shorter
from bot.logger import logger
from bot.utils.download_vm import download_external, get_video_duration_minutes
from bot.handlers.url import pending_urls
from bot.utils.cleanup import remove_temp_files
import asyncio
import html
import os
from users.models import not_enough_minutes_to_download



router = Router(name='callback')



@router.callback_query(F.data == "summarize")
async def handler_cut_back(callback: CallbackQuery):
    message_text = str(callback.message.text)

    logger.info('got a callback summarize')

    # --- remove button ---
    await callback.message.edit_reply_markup(reply_markup=None)

    # --- answer on callback ---
    await callback.answer()


    logger.info('btn summarize pressed')
    short_text = await make_text_shorter(message_text)



    await callback.message.answer(
        text=f'<blockquote>{html.escape(short_text)}</blockquote>',
        parse_mode='HTML',
        disable_web_page_preview=True

    )



@router.callback_query(F.data == "cancel")
async def handler_cancel(callback: CallbackQuery):
    logger.info('btn cancel was pressed')

    await callback.answer()

    if callback.message:
        await callback.message.delete()




@router.callback_query(F.data == 'delete')
async def handler_delete(callback: CallbackQuery):
    user_id = callback.from_user.id
    name = callback.from_user.first_name

    logger.info(f'btn delete was pressed by: {user_id}')


    await callback.answer()
    await delete_account(user_id)


    text = await get_texts(DeleteAccountContent)
    response = text.deleted_text.replace('{name}', str(name))

    await callback.message.answer(
        text=response,
        parse_mode='HTML'
    )



@router.callback_query(F.data.startswith("selection_"))
async def quality_selected(callback: CallbackQuery):
    logger.info('got callback touch')


    user_id = callback.from_user.id

    await callback.answer()



    # --- getting texts ---
    data = await get_texts(DownloadMediaContent)

    downloading_text = data.downloading_content_text
    downloaded_content_text = data.downloaded_content_text
    quality_is_not_available_text = data.quality_is_not_available
    something_went_wrong_text = data.error_text


    # --- getting url from list ---
    url = pending_urls.pop(callback.from_user.id, None)
    height = callback.data.removeprefix("selection_").removesuffix("p")


    duration_video = await get_video_duration_minutes(url)
    logger.info(duration_video)

    if duration_video is None:
        await callback.message.answer('Видео не доступно. Проверьте доступность видео. Важно мы не может скачивать прямые трансляции')
        return


    if await not_enough_minutes_to_download(user_id, int(duration_video)):
        await callback.message.answer('у вас на балансе не достаточно минут для скачивания этого видео, подождите до завтра, завтра мы начислим дополнительное время')
        return



    # --- sending a status of downloading ---
    await callback.message.delete() # --- removing the quality selection ---
    status = await callback.message.answer(downloading_text, parse_mode='HTML')


    path = None

    try:
        # --- we send the download in a separate stream ---
        path, video_width, video_height = await asyncio.to_thread(download_external, url, height)


        if path == 'error':
            await status.edit_text(something_went_wrong_text, parse_mode='HTML')
            return


        if path == 'This quality is not available.':
            await status.edit_text(quality_is_not_available_text, parse_mode='HTML')
            return



        size_bytes = os.path.getsize(path)
        logger.info(f"size: {size_bytes / 1_000_000:.1f} MB")

        if size_bytes > 50_000_000:
            await callback.message.answer('Файл слишком большой мы не может отправить по Telegram')
            return

        # --- if audio, send like audio ---
        if height == 'mp3':
            await callback.message.answer_audio(FSInputFile(path))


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