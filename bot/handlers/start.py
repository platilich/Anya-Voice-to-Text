from aiogram import Router
from aiogram.filters import Command, CommandObject
from aiogram.types import Message
import html


from bot_content.models.start import StartContent
from bot_content.models.reference import TextsReferenceLinks
from bot_content.services import get_text_message, get_image_message


from bot.middlewares.filters import check_user
from bot.keyboards.langauge import build_choice_lang_keyboard
from bot.logger import logger
from users.models import get_language_code


router = Router(name='start')


@router.message(Command("start"))
async def cmd_start(message: Message, command: CommandObject):
    logger.info('got a command /start')


    name = message.from_user.first_name
    user_id = message.from_user.id
    owner_url_user_id = command.args


    status_user = await check_user(message=message, owner_url_user_id=owner_url_user_id)

    if status_user == 'spammer':
        logger.info(f'user {user_id} is spammer, ignore)')
        return



    logger.info(f'--- USER STATUS: {status_user}')


    # --- loading content ---
    texts = await get_text_message(StartContent)
    image = await get_image_message(StartContent)
    lang_code = await get_language_code(user_id)


    logger.info(f'=== user_id: {user_id}. lang code: {lang_code} ===')

    keyboard = await build_choice_lang_keyboard()




    if status_user == 'new_user_via_ref_link':
        logger.info('user is new and from ref link!')


        # --- getting a text from bd and replacing name to real name ---
        response = texts.start_text_invited_user.replace('{name}', html.escape(name))


        try:
            await message.answer_photo(
                photo=image,
                caption=response,
                parse_mode='HTML',
                reply_markup=keyboard
            )


        except Exception as e:
            logger.info(f'failed send /start to {message.from_user.id}: {e}')


        # --- for owner url: friend followed the link ---
        texts = await get_text_message(TextsReferenceLinks)
        image = await get_image_message(TextsReferenceLinks)

        response = texts.ref_link_success_owner.replace('{name}', html.escape(name))

        await message.bot.send_photo(
            chat_id=owner_url_user_id,
            photo=image,
            caption=response,
            parse_mode='HTML'
        )

        return




    # --- path ---
    texts = await get_text_message(StartContent)


    response = getattr(texts, f'start_text_{lang_code}')
    response = response.replace('{name}', html.escape(name))



    if status_user == 'old':
        await message.answer_photo(
            caption=response,
            photo=image,
            parse_mode='HTML'
        )


        return


    logger.info('sending a message to user...')

    await message.answer_photo(
        caption=response,
        photo=image,
        parse_mode='HTML',
        reply_markup=keyboard
    )