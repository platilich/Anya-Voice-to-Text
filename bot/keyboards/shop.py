from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from bot_content.models import get_texts, ShopTexts


async def build_shop_keyboard(invoice_link):
    data = await get_texts(ShopTexts)

    button_buy_title = data.button_buy
    button_terms = data.button_terms_title


    pay = InlineKeyboardButton(text=str(button_buy_title), url=str(invoice_link))
    terms = InlineKeyboardButton(text=str(button_terms), url='https://telegra.ph/Terms-of-Service--Refund-Policy-10-17')
    btn_back = InlineKeyboardButton(text='Back', callback_data='go_back_to_home')


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [pay, terms],
            [btn_back],
        ]
    )


    return keyboard