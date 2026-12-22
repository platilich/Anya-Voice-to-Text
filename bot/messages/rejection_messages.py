from bot.logger import logger
from bot_content.models.transcription import TranscriptionContent
from bot_content.services import get_text_message, get_image_message
import os
from aiogram.types import ReactionTypeEmoji
import html



async def send_more_than_fifteen_minutes(message):
    try:
        texts = await get_text_message(TranscriptionContent)

        response = texts.too_long

        await message.answer(
            text=html.escape(response),
            parse_mode='HTML'

        )


    except Exception as e:
        logger.info(f'failed send too long message: {e}')




async def failed_downloaded_file(message):
    texts = await get_text_message(TranscriptionContent)
    response = texts.failed_downloading


    try:
        logger.error("An error occurred, unable to download the user's message. Attempting to notify the user about the problem.")

        await message.answer(
            text=html.escape(response),
            parse_mode='HTML'
        )


    except Exception as e:
        logger.error(f'Failed to send message to user: {e}')





# --- function for sending error messages to user ---
async def failed_message(message):
    logger.info(f'send service unavailable | {message.from_user.id}')

    # --- inform the user about the error ---
    # --- reaction emoji and sticker ---
    await message.react([ReactionTypeEmoji(emoji="😢")])

    # --- send message about error ---
    texts = await get_text_message(TranscriptionContent)
    response = texts.service_unavailable

    await message.answer(text=html.escape(response), parse_mode='HTML')




# --- function for sending problem with Gemini API keys message to admin ---
async def notify_admin_no_keys(bot):
    # --- extract admin id from .env ---
    admin_id = os.getenv("ADMIN_ID")


    logger.info('an attempt to notify the admin that the API keys are missing')


    # --- send message to inform admin about problem with Gemini API keys ---
    texts = await get_text_message(TranscriptionContent)
    response = texts.admin_keys


    if admin_id:
        logger.info(f'notify admin {admin_id}')
        try:
            await bot.send_message(
                chat_id=int(admin_id),
                text=html.escape(response),
                parse_mode="HTML",
            )

        except Exception as admin_err:
            logger.error(f'failed notify admin: {admin_err}')

    else:
        logger.info('no ADMIN_ID, cant notify')




async def send_message_not_enough_seconds(message):
    user_id = message.from_user.id
    name = message.from_user.first_name


    # --- getting a text for message from limits text ---
    texts = await get_text_message(TranscriptionContent)
    response = texts.about_limits.replace('{name}', html.escape(name or ''))


    logger.info(f'User {user_id} doesn’t have enough seconds in their balance')

    await message.answer(
        text=html.escape(response),
        parse_mode='HTML'
    )




async def gemini_limits(message):
    texts = await get_text_message(TranscriptionContent)
    response = texts.gemini_limits_ended

    await message.answer(
        text=response,
        parse_mode='HTML'
    )


    admin_id = os.getenv("ADMIN_ID")

    if admin_id:
        logger.info(f'notify admin {admin_id}')

        response = texts.admin_limits

        try:
            await message.bot.send_message(
                chat_id=int(admin_id),
                text=html.escape(response),
                parse_mode="HTML",
            )


        except Exception as admin_err:
            logger.error(f'failed notify admin: {admin_err}')


    else:
        logger.info('no ADMIN_ID, cant notify')




async def send_message_little_longer(message):
    texts = await get_text_message(TranscriptionContent)
    response = texts.new_attempt_recognise

    await message.answer(
        text=html.escape(response),
        parse_mode='HTML'
    )




async def gemini_limits_or_failed(message):
    logger.info(f'send service unavailable | {message.from_user.id}')

    # --- inform the user about the error ---
    # --- reaction emoji and sticker ---
    await message.react([ReactionTypeEmoji(emoji="😢")])


    # --- send message about error ---
    texts = await get_text_message(TranscriptionContent)
    response = texts.service_unavailable


    await message.answer(response, parse_mode='HTML')


    admin_id = os.getenv("ADMIN_ID")


    if admin_id:
        logger.info(f'notify admin {admin_id}')
        response = texts.admin_limits

        try:
            await message.bot.send_message(
                chat_id=int(admin_id),
                text=html.escape(response),
                parse_mode="HTML",
            )


        except Exception as admin_err:
            logger.error(f'failed notify admin: {admin_err}')


    else:
        logger.info('no ADMIN_ID, cant notify')