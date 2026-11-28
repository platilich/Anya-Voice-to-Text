from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CopyTextButton, ReplyKeyboardMarkup
from bot_messages.models import Buttons
from bot_messages.models import get_text



# --- creating keyboard ---
async def keyboard_summarize():
    button_name = await get_text(model=Buttons, key='button_summarize_title')

    summarize = InlineKeyboardButton(text=str(button_name), callback_data="summarize")


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [summarize],
        ]
    )

    return keyboard




async def keyboard_copy(data):
    button_name = await get_text(model=Buttons, key='button_copy_title')

    copy = InlineKeyboardButton(text=str(button_name), copy_text=CopyTextButton(text=data))

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [copy],
        ]
    )


    return keyboard




async def keyboard_donate():
    button_pay_title = await get_text(model=Buttons, key='button_gift_one_star')


    pay = InlineKeyboardButton(text=str(button_pay_title), pay=True)

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [pay],
        ]
    )


    return keyboard



async def keyboard_shop():
    button_buy_title = await get_text(model=Buttons, key='button_buy')
    button_terms = await get_text(model=Buttons, key='button_terms_title')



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
    cancel_txt = await get_text(model=Buttons, key='button_cancel')
    delete_txt = await get_text(model=Buttons, key='button_delete')


    btn_cancel = InlineKeyboardButton(text=str(cancel_txt), callback_data='cancel')
    btn_delete = InlineKeyboardButton(text=str(delete_txt), callback_data='delete')


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_delete, btn_cancel],
        ]
    )


    return keyboard