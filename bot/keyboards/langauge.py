from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


async def build_choice_lang_keyboard():
    btn_en = InlineKeyboardButton(text='🇬🇧 English', callback_data='set_en')
    btn_ru = InlineKeyboardButton(text='🇷🇺 Russian', callback_data='set_ru')
    btn_sr = InlineKeyboardButton(text='🇷🇸 Serbian', callback_data='set_sr')


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_en, btn_ru, btn_sr]
        ]
    )


    return keyboard