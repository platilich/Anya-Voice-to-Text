from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from bot_content.models import get_texts, DeleteAccountContent


async def build_delete_account_keyboard():
    data = await get_texts(DeleteAccountContent)

    cancel_txt = data.cancel_button_text
    delete_txt = data.delete_button_text

    btn_cancel = InlineKeyboardButton(text=cancel_txt, callback_data='cancel_delete_account')
    btn_delete = InlineKeyboardButton(text=delete_txt, callback_data='delete_account')


    return InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_delete, btn_cancel],
        ]
    )




async def build_delete_account_final_keyboard():
    btn_delete = InlineKeyboardButton(text='Delete', callback_data='delete_account_sure')
    btn_back = InlineKeyboardButton(text='Cancel', callback_data='btn_profile')

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_delete],
            [btn_back]
        ]
    )


    return keyboard
