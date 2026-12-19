from aiogram import F, Router
from aiogram.types import CallbackQuery, InputMediaPhoto

from bot.keyboards.profile import build_profile_keyboard

from logger import logger
from bot.middlewares.filters import user_spammer
from bot_content.models import (
    ProfileMessages,
    get_content,
)

from users.models import get_data_user



router = Router(name='profile')



@router.callback_query(F.data.in_ ({'go_profile', 'go_back_to_profile'}))
async def handler_profile(callback: CallbackQuery):
    await callback.answer()

    user_id = callback.from_user.id


    if await user_spammer(user_id):
        logger.info(f'the user has been marked as spam: {user_id}')
        return


    logger.info('получили нажатие')

    # --- form a message ---
    data = await get_content(ProfileMessages)
    texts = data[0]
    image = data[1]


    # --- replace to real user data ---
    user = await get_data_user(user_id)

    user_id = user.user_id
    name = user.name
    nickname = user.nickname

    if nickname is None:
        nickname = '-'



    created_at = user.created_at.strftime("%m/%d/%y")

    text = (texts
            .text.replace('{user_id}', str(user_id))
            .replace('{name}', str(name))
            .replace('{nickname}', str(nickname))
            .replace('{created_at}', str(created_at))
    )


    # --- keyboard ---
    keyboard = await build_profile_keyboard(user_id)


    await callback.message.edit_media(
        media=InputMediaPhoto(
            media=image,
            caption=text,
            parse_mode='HTML'
        ),
        reply_markup=keyboard,
    )