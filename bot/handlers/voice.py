from aiogram import Router, F, Bot, types
from aiogram.types import ReactionTypeEmoji, FSInputFile, CallbackQuery
import asyncio
import html

from bot.utils.download import download_file
from bot.services.recognition import recognize
from bot.keyboards.transcription import build_summarize_keyboard
from bot.utils.cleanup import remove_temp_files
from bot.logger import logger
from bot_content.models.transcription import TranscriptionContent
from bot_content.services import get_content
from bot.middlewares.filters import check_user
from bot.middlewares.permission_recognize import not_enough_minutes


from bot.messages.rejection_messages import (failed_downloaded_file,
                                            failed_message,
                                            gemini_limits,
                                            send_message_little_longer,
                                            notify_admin_no_keys,
                                            gemini_limits_or_failed)

from users.models import increase_count_recognise
from collections import defaultdict
from bot.services.cutback import make_text_shorter

from users.models import spend_seconds, add_seconds




router = Router(name='voice')


user_locks = defaultdict(asyncio.Lock)



async def get_user_lock(user_id: int) -> asyncio.Lock:
    if user_id not in user_locks:
        user_locks[user_id] = asyncio.Lock() # --- add user into the list ---

    return user_locks[user_id]





async def send_start_recognise(user_id, path: str):
    max_attempt = 3


    for attempt in range(1, max_attempt + 1):
        result = await recognize(user_id, path)

        code = result[0]
        result = result[1]


        if code == 0: # success
            logger.info('successful recognized we increase code 0 and the result')
            return code, result


        if code == 404: # not found keys
            logger.error('error, there is not a single key we return code 404 and None')
            return code, None


        if code == 429: # gemini account limits
            logger.warning("The limits on our Gemini AI API account have ended")
            return code, None



        if code in (500, 503, 504) and attempt < max_attempt: # temporary error
            logger.warning(
                f"gemini code: {code} temporary error"
                f"repeat after 30 seconds, try {attempt + 1}/{max_attempt}"
            )
            await asyncio.sleep(30)
            continue



    return None, None






@router.message(F.voice | F.video_note)
async def handle_video_note(message: types.Message, bot: Bot):
    user_id = message.from_user.id
    file_obj = message.voice or message.video_note
    duration_voice_message = file_obj.duration


    logger.info('got a audio/video_note')


    if await check_user(message=message, duration_voice_message=duration_voice_message) == 'bad':
        return



    # --- execution queue ---
    async with user_locks[user_id]:
        temp_files = []

        try:
            if await not_enough_minutes(message, duration_voice_message):
                return


            # --- sending reaction ---
            logger.info("sending reaction")
            await message.react([ReactionTypeEmoji(emoji='❤️')])

            logger.info("sending typing action")
            await bot.send_chat_action(chat_id=message.chat.id, action='typing')



            # --- increasing the time used for the limits ---
            await spend_seconds(user_id, duration_voice_message)




            # --- download the file ---
            try:
                temp_files = await download_file(bot, message, file_obj)

            except Exception as e:
                await add_seconds(user_id, duration_voice_message)
                await failed_downloaded_file(message)
                logger.critical(f'failed to reply to user: {e}')
                return



            # --- calling the function to recognize audio. path to function recognize: bot/utils/audio_recogniation.py
            if len(temp_files) > 1:
                code, result = await send_start_recognise(user_id, temp_files[1])

            else:
                code, result = await send_start_recognise(user_id, temp_files[0])


            logger.info(result)


            data = await get_content(TranscriptionContent)
            texts = data[0]

            button_summarize_is_work = texts.summarize_button_is_active

            # --- if success ---
            if code == 0:
                logger.info(f'recognised: {result}')

                count_words = len(result.split())


                # --- increase statistic ---
                await increase_count_recognise(user_id)


                if count_words > 4096:
                    with open('anya-voice-to-text', 'w+') as file:
                        file.write(str(result))
                        file.close()


                    # --- create a file object ---
                    file_to_send = FSInputFile(path="anya-voice-to-text")

                    await message.bot.send_document(chat_id=message.chat.id, document=file_to_send)

                    return



                if count_words > 50 and button_summarize_is_work:
                    keyboard = await build_summarize_keyboard()

                    await message.reply(
                        text=f'<blockquote>{html.escape(str(result))}</blockquote>',
                        disable_web_page_preview=True,
                        parse_mode='HTML',
                        reply_markup=keyboard
                    )

                    return


                await message.reply(
                    text=f'<blockquote>{html.escape(str(result))}</blockquote>',
                    disable_web_page_preview=True,
                    parse_mode='HTML'
                )


            # --- not found keys ---
            elif code == 404:
                logger.error('error, there is not a single key we return code 404 and None')
                await failed_message(message)
                await notify_admin_no_keys(bot)


            # --- gemini account limits ---
            elif code == 429:
                await send_message_little_longer(message)


            # --- temporary error ---
            elif code in (500, 503, 504):
                logger.info('we write about our limits in gemini api')
                await gemini_limits(message)



            # --- if the function returned None everywhere in case none of ---
            # --- the options and butts ran out and we were never able to recognize anything ---
            else:
                await gemini_limits_or_failed(message)



        except Exception as e:
            logger.critical(f'failed process voice: {e}')

            # --- reduce used seconds ---
            await add_seconds(user_id, duration_voice_message)


            await failed_message(message)



        finally:
            try:
                remove_temp_files(temp_files)

            except Exception as e:
                logger.info(f"the user's temporary files could not be deleted: {e}")




@router.callback_query(F.data == "go_summarize")
async def handler_cut_back(callback: CallbackQuery):
    await callback.answer()

    logger.info('callback go_summarize pressed')

    user_id = callback.from_user.id

    if await check_user(user_id):
        logger.info(f'callback go_summarize. the user has been marked as spam: {user_id}.')
        return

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