from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CopyTextButton
from bot_content.models import (
    get_texts, TranscriptionContent, ProfileMessages,
    DonationMessages, DeleteAccountContent, ShopTexts
)


# --- creating keyboard ---
async def keyboard_summarize():
    data = await get_texts(TranscriptionContent)

    summarize = InlineKeyboardButton(text=str(data.summarize_button_text), callback_data="summarize")


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [summarize],
        ]
    )

    return keyboard




async def keyboard_copy(url):
    data = await get_texts(ProfileMessages)
    button_name = data.button_copy_title

    copy = InlineKeyboardButton(text=str(button_name), copy_text=CopyTextButton(text=url))

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [copy],
        ]
    )


    return keyboard




async def keyboard_donate():
    data = await get_texts(model=DonationMessages)


    button_pay_title = data.button_gift_one_star

    pay = InlineKeyboardButton(text=str(button_pay_title), pay=True)

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [pay],
        ]
    )


    return keyboard



async def keyboard_shop():
    data = await get_texts(ShopTexts)

    button_buy_title = data.button_buy
    button_terms = data.button_terms_title


    pay = InlineKeyboardButton(text=str(button_buy_title), pay=True)
    terms = InlineKeyboardButton(text=str(button_terms), url='https://telegra.ph/Terms-of-Service--Refund-Policy-10-17')


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [pay],
            [terms],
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




# --- keyboard choice ---
async def create_keyboard_choice():
    btn_240p = InlineKeyboardButton(text='240p', callback_data='selection_240p')
    btn_360p = InlineKeyboardButton(text='360p', callback_data='selection_360p')
    btn_480p = InlineKeyboardButton(text='480p', callback_data='selection_480p')
    btn_720p = InlineKeyboardButton(text='720p', callback_data='selection_720p')
    btn_1080p = InlineKeyboardButton(text='1080p', callback_data='selection_1080p')
    btn_4k = InlineKeyboardButton(text='2160p', callback_data='selection_2160p')
    btn_mp3 = InlineKeyboardButton(text='🎧 mp3', callback_data='selection_mp3')


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_240p, btn_360p],
            [btn_480p, btn_720p],
            [btn_1080p, btn_4k],
            [btn_mp3],

        ]
    )


    return keyboard