from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from bot_content.models import ManageHomeKeyboard, get_title_buttons_for_keyboard


async def build_home_keyboard():
    buttons = await get_title_buttons_for_keyboard(ManageHomeKeyboard)

    profile = InlineKeyboardButton(text=str(buttons.btn_profile), callback_data='go_profile')
    usage = InlineKeyboardButton(text=str(buttons.btn_usage), callback_data='go_usage')
    shop = InlineKeyboardButton(text=str(buttons.btn_shop), callback_data='go_shop')
    about = InlineKeyboardButton(text=str(buttons.btn_about), url='google.com')

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [profile, usage],
            [shop, about]
        ]
    )

    return keyboard




async def build_back_to_home_keyboard():
    btn_back = InlineKeyboardButton(text='Back', callback_data='go_back_to_home')


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_back]
        ]
    )

    return keyboard
