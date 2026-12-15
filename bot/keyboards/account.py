from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup




async def build_delete_account_sure_keyboard():
    btn_delete = InlineKeyboardButton(text='Delete', callback_data='go_delete_account_sure')
    btn_back = InlineKeyboardButton(text='Cancel', callback_data='go_back_to_profile')

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_delete],
            [btn_back]
        ]
    )


    return keyboard
