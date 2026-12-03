from aiogram import Router, types
from aiogram.filters import Command
from bot.utils.uploader_img import get_image

from bot.middlewares.filters import check_user
from bot.utils import profile_form
from bot.logger import logger
from bot.keyboards.create_keyboard import keyboard_copy
from bot_content.models import get_texts, ProfileMessages

router = Router(name='command_profile')



@router.message(Command("profile"))
async def profile(message: types.Message):
    user_id = message.from_user.id
    name = message.from_user.first_name

    logger.info('got a command /profile')



    # --- the function for updating user data will also return True if the user is banned ---
    if await check_user(message=message) == 'bad':
        return



    # --- function for generating a message for /profile ---
    message_text = await profile_form.profile_message(user_id, name)

    keyboard = await keyboard_copy(f'https://t.me/anya_voice_to_text_bot?start={user_id}')



    # --- path ---
    data = await get_texts(ProfileMessages)
    photo = await get_image(data.image)



    await message.answer_photo(
        photo=photo,
        caption=message_text,
        parse_mode='HTML',
        reply_markup=keyboard,
        disable_web_page_preview=True
    )