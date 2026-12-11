from aiogram import Router, types
from aiogram.filters import Command, CommandObject
import html

from bot_content.models import StartContent, TextsReferenceLinks, get_texts
from bot.middlewares.filters import check_user
from bot.logger import logger
from bot.utils.uploader_img import get_image
from bot.keyboards.create_keyboard import home_keyboard


router = Router(name='command_start')



@router.message(Command("start"))
async def cmd_start(message: types.Message, command: CommandObject):
    name = message.from_user.first_name
    owner_url_user_id = command.args


    logger.info('got a command /start')



    status_user = await check_user(message=message, owner_url_user_id=owner_url_user_id)


    if status_user == 'bad':
        logger.info('user is bad, ignore)')
        return


    data = await get_texts(StartContent)
    keyboard = await home_keyboard()


    # --- uploading images --
    image = data.image

    instruction_image = await get_image(image)


    if status_user == 'new':
        logger.info('user is new and from ref link!')


        # --- getting a text from bd and replacing name to real name ---

        response = data.start_text_invited_user.replace('{name}', html.escape(name))


        try:
            logger.info('sending a message to user...')
            await message.answer_photo(
                photo=instruction_image,
                caption=response,
                parse_mode='HTML',
                reply_markup=keyboard
            )


        except Exception as e:
            logger.info(f'failed send /start to {message.from_user.id}: {e}')


        # --- for owner url: friend followed the link ---
        data = await get_texts(TextsReferenceLinks)

        response = data.ref_link_success_owner.replace('{name}', html.escape(name))
        free_minutes = await get_image(data.ref_link_success_new_user_image)


        await message.bot.send_photo(
            chat_id=owner_url_user_id,
            photo=free_minutes,
            caption=response,
            parse_mode='HTML',
            reply_markup=keyboard
        )

        return



    if status_user == 'old':
        # --- path ---
        data = await get_texts(StartContent)

        response = data.start_text.replace('{name}', html.escape(name))


        try:
            logger.info('sending a message to user...')

            await message.answer_photo(
                caption=response,
                photo=instruction_image,
                parse_mode='HTML',
                reply_markup=keyboard
            )

        except Exception as e:
            logger.info(f'failed send /start to {message.from_user.id}: {e}')