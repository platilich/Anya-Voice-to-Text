from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


async def create_keyboard_choice():
    btn_240p = InlineKeyboardButton(text='240p', callback_data='selection_240p')
    btn_360p = InlineKeyboardButton(text='360p', callback_data='selection_360p')
    btn_480p = InlineKeyboardButton(text='480p', callback_data='selection_480p')
    btn_720p = InlineKeyboardButton(text='720p', callback_data='selection_720p')
    btn_4k = InlineKeyboardButton(text='4K', callback_data='selection_2160p')
    btn_mp3 = InlineKeyboardButton(text='🎧 mp3', callback_data='selection_mp3')
    btn_notes = InlineKeyboardButton(text='Make notes', callback_data='selection_make_notes')

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_240p, btn_360p],
            [btn_480p, btn_720p],
            [btn_4k, btn_mp3],
            [btn_notes]
        ]
    )

    return keyboard