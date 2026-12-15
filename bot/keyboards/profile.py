from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CopyTextButton
from transcription.models import user_have_key


async def build_profile_keyboard(user_id):
    btn_copy_my_link = InlineKeyboardButton(
        text='Copy',
        copy_text=CopyTextButton(text=f'https://t.me/anya_voice_to_text_bot?start={user_id}')
    )

    btn_add_key = InlineKeyboardButton(text='Add key', callback_data='go_add_key')
    btn_delete_my_key = InlineKeyboardButton(text='Delete key', callback_data='go_delete_key')
    btn_delete_my_account = InlineKeyboardButton(text='Delete my account', callback_data='go_delete_account')
    btn_back = InlineKeyboardButton(text='Back', callback_data='go_back_to_home')


    if await user_have_key(user_id):
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [btn_copy_my_link, btn_delete_my_key],
                [btn_delete_my_account, btn_back],
            ]
        )

        return keyboard


    else:
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [btn_copy_my_link, btn_add_key],
                [btn_delete_my_account, btn_back],
            ]
        )

        return keyboard



async def build_back_to_profile_keyboard():
    btn_back = InlineKeyboardButton(text='Back', callback_data='go_back_to_profile')


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_back]
        ]
    )


    return keyboard