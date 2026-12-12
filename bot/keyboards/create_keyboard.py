from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CopyTextButton
from bot_content.models import (
    get_texts, TranscriptionContent, DeleteAccountContent, ShopTexts
)


# --- creating keyboard ---
async def home_keyboard():
    btn_profile = InlineKeyboardButton(text='Profile', callback_data='btn_profile')
    btn_shop = InlineKeyboardButton(text='Shop', callback_data='shop')
    btn_about = InlineKeyboardButton(text='Privacy', callback_data='privacy')



    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_profile, btn_shop],
            [btn_about]
        ]
    )

    return keyboard




async def profile_keyboard(user_id):
    btn_copy_my_link = InlineKeyboardButton(text='Copy', copy_text=CopyTextButton(text=f'https://t.me/anya_voice_to_text_bot?start={user_id}'))
    btn_add_key = InlineKeyboardButton(text='Add key', callback_data='add_key')
    btn_delete_my_key = InlineKeyboardButton(text='Delete key', callback_data='delete_key')
    btn_back = InlineKeyboardButton(text='Back', callback_data='back')

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_copy_my_link, btn_add_key],
            [btn_delete_my_key],
            [btn_back]
        ]
    )

    return keyboard


async def keyboard_summarize():
    data = await get_texts(TranscriptionContent)

    summarize = InlineKeyboardButton(text=str(data.summarize_button_text), callback_data="summarize")


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [summarize],
        ]
    )

    return keyboard





async def keyboard_shop(invoice_link):
    data = await get_texts(ShopTexts)

    button_buy_title = data.button_buy
    button_terms = data.button_terms_title


    pay = InlineKeyboardButton(text=str(button_buy_title), url=str(invoice_link))
    terms = InlineKeyboardButton(text=str(button_terms), url='https://telegra.ph/Terms-of-Service--Refund-Policy-10-17')
    btn_back = InlineKeyboardButton(text='Back', callback_data='back')


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [pay, terms],
            [btn_back],
        ]
    )


    return keyboard




async def keyboard_delete_account():
    data = await get_texts(DeleteAccountContent)

    cancel_txt = data.cancel_button_text
    delete_txt = data.delete_button_text


    btn_cancel = InlineKeyboardButton(text=cancel_txt, callback_data='cancel')
    btn_delete = InlineKeyboardButton(text=delete_txt, callback_data='delete')


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_delete, btn_cancel],
        ]
    )


    return keyboard


async def keyboard_back():
    btn_back = InlineKeyboardButton(text='Back', callback_data='back')


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_back]
        ]
    )

    return keyboard



async def keyboard_copy(user_id):
    btn_copy = InlineKeyboardButton(text='Copy', copy_text=CopyTextButton(text=f'https://t.me/anya_voice_to_text_bot?start={user_id}'))


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_copy]
        ]
    )


    return keyboard




async def deleting_account_keyboard():
    btn_delete = InlineKeyboardButton(text='Delete', callback_data='delete_account_sure')
    btn_back = InlineKeyboardButton(text='Cancel', callback_data='btn_profile')

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_delete],
            [btn_back]
        ]
    )


    return keyboard




async def keyboard_back_to_profile():
    btn_back = InlineKeyboardButton(text='Back', callback_data='btn_back_to_profile')


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_back]
        ]
    )


    return keyboard



async def keyboard_privacy():
    btn_delete_account = InlineKeyboardButton(text='Delete account', callback_data='delete_account')
    btn_back = InlineKeyboardButton(text='Back', callback_data='btn_back_to_profile')


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_delete_account],
            [btn_back]
        ]
    )


    return keyboard