from aiogram import F, Router
from aiogram.types import CallbackQuery, FSInputFile, InputMediaPhoto

from bot_content.models import get_texts, ProfileMessages, get_image
from bot.keyboards.profile import build_profile_keyboard

from logger import logger
from utils.profile_form import profile_message
from bot.middlewares.filters import user_spammer


router = Router(name='profile')



@router.callback_query(F.data.in_ ({'go_profile', 'go_back_to_profile'}))
async def handler_profile(callback: CallbackQuery):
    await callback.answer()

    user_id = callback.from_user.id
    name = callback.from_user.first_name

    if await user_spammer(user_id):
        logger.info(f'the user has been marked as spam: {user_id}')
        return




    logger.info('получили нажатие')

    # --- function for generating a message for /profile ---
    message_text = await profile_message(user_id, name)



    keyboard = await build_profile_keyboard(user_id)


    # --- path ---
    data = await get_texts(ProfileMessages)
    image = await get_image(ProfileMessages)#, data.image)


    await callback.message.edit_media(
        media=InputMediaPhoto(
            media=image,
            caption=message_text,
            parse_mode='HTML'
        ),
        reply_markup=keyboard,
    )