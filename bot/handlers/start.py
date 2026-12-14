from tabnanny import check

from aiogram import Router, F
from aiogram.filters import Command, CommandObject
from aiogram.types import Message, CallbackQuery
import html

from bot_content.models import StartContent, TextsReferenceLinks, get_texts
from bot.middlewares.filters import check_user, user_spammer
from bot.logger import logger
from bot.utils.uploader_img import get_image
from bot.keyboards.home import build_home_keyboard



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


    # --- getting texts and keyboard ---
    data = await get_texts(StartContent)
    keyboard = await build_home_keyboard()


    # --- uploading images --
    image = data.image
    instruction_image = await get_image(image)


    if status_user == 'new_user_via_ref_link':
        logger.info('user is new and from ref link!')


        # --- getting a text from bd and replacing name to real name ---
        response = data.start_text_invited_user.replace('{name}', html.escape(name))


        try:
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




@router.callback_query(F.data == 'go_back_to_home')
async def func_go_back(callback: CallbackQuery):
    user_id = callback.from_user.id
    name = callback.from_user.first_name


    if await user_spammer(user_id):
        logger.info(f'the user has been marked as spam: {user_id}')
        return



    data = await get_texts(StartContent)
    response = data.start_text.replace('{name}', html.escape(name))

    keyboard = await build_home_keyboard()


    try:
        logger.info('sending a message to user...')

        await callback.message.edit_caption(
            caption=response,
            #photo=instruction_image,
            parse_mode='HTML',
            reply_markup=keyboard
        )

    except Exception as e:
        logger.info(f'failed send /start to {user_id}: {e}')
