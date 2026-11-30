from aiogram import Router, types
from aiogram.filters import Command, CommandObject

from bot_messages.models import StartMessageSettings, get_text
from reference_links.models import get_texts_for_reference

from bot.middlewares.filters import check_user
from bot.logger import logger
from bot.utils.uploader_img import get_image


import html




router = Router(name='command_start')




@router.message(Command("start"))
async def cmd_start(message: types.Message, command: CommandObject):
    name = message.from_user.first_name
    user_id = message.from_user.id
    owner_url_user_id = command.args


    logger.info('got a command /start')



    status_user = await check_user(message=message, owner_url_user_id=owner_url_user_id)


    if status_user == 'bad':
        logger.info('user is bad, ignore)')
        return



    # --- uploading images --
    instruction_image = await get_image("instruction.jpeg")
    free_minutes = await get_image("free_minutes.jpeg")


    if status_user == 'new':
        logger.info('user is new and from ref link!')


        # --- getting a text from bd and replacing name to real name ---
        text = await get_text(StartMessageSettings, key='start_text_invited_user')
        response = text.replace('{name}', html.escape(name))



        try:
            logger.info('sending a message to user...')
            await message.answer_photo(
                photo=instruction_image,
                caption=response,
                parse_mode='HTML'
            )


        except Exception as e:
            logger.info(f'failed send /start to {message.from_user.id}: {e}')

        # 2. your friend followed the link! Here are 3 minutes for you!
        for_owner_url = await get_texts_for_reference(key='ref_link_success_owner')

        response = for_owner_url.replace('{name}', html.escape(name))


        await message.bot.send_photo(
            chat_id=owner_url_user_id,
            photo=free_minutes,
            caption=response,
            parse_mode='HTML',
        )

        return



    if status_user == 'old':


        # --- path ---
        text = await get_text(StartMessageSettings, key='start_text')

        response = text.replace('{name}', html.escape(name))



        try:
            logger.info('sending a message to user...')

            await message.answer_photo(
                caption=response,
                photo=instruction_image,
                parse_mode='HTML'
            )



        except Exception as e:
            logger.info(f'failed send /start to {message.from_user.id}: {e}')