from profile import Profile

from aiogram import Router, F
from aiogram.types import CallbackQuery, InputMediaPhoto

from users.models import get_usage_for_profile, get_voice_processed_over_time
from bot_content.models import get_content, CallbackUsage, ProfileMessages
from bot.keyboards.home import build_back_to_home_keyboard
from logger import logger

router = Router(name='usage')



@router.callback_query(F.data == 'go_usage')
async def callback_usage(callback: CallbackQuery):
    await callback.answer()

    logger.info('обратный вызов go_usage')

    user_id = callback.from_user.id


    # --- data ---
    seconds_balance = await get_usage_for_profile(user_id)
    count_processed = await get_voice_processed_over_time(user_id)


    # --- texts and image ---
    data = await get_content(CallbackUsage)
    texts = data[0]
    image = data[1]

    balance = texts.balance.replace('{seconds_balance}', str(seconds_balance))
    processed = texts.count_processed.replace('{count_processed}', str(count_processed))
    about = texts.about

    usage_text = f'{balance}\n{processed}\n{about}'


    # --- keyboard ---
    keyboard = await build_back_to_home_keyboard()



    await callback.message.edit_media(
        InputMediaPhoto(
            media=image,
            caption=usage_text
        ),
        reply_markup=keyboard)