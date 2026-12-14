from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


async def build_home_keyboard():
    btn_profile = InlineKeyboardButton(text='Profile', callback_data='go_profile')
    btn_shop = InlineKeyboardButton(text='Shop', callback_data='go_shop')

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_profile, btn_shop],
        ]
    )

    return keyboard




async def build_back_to_home_keyboard():
    btn_back = InlineKeyboardButton(text='Back', callback_data='go_back')


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_back]
        ]
    )

    return keyboard
