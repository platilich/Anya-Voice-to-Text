from aiogram import F, Router, types
from aiogram.filters import Command
from aiogram.types import LabeledPrice

from bot.keyboards.create_keyboard import keyboard_donate
from bot.logger import logger

from bot_content.models import DonationMessages, get_texts
from donations.models import get_donation_price

from bot.utils.uploader_img import get_image
import html


router = Router(name="command_donate")


DONATION_PAYLOAD = "donate_1_star"


@router.message(Command("donate"))
async def command_donate(message: types.Message):
    logger.info("command /donate")


    keyboard = await keyboard_donate()

    # --- from bot_content ---
    data = await get_texts(DonationMessages)

    invoice_title = data.invoice_title
    invoice_description = data.invoice_description
    photo = await get_image(data.image_invoice)


    # --- price --
    amount = await get_donation_price()



    await message.answer_photo(
        photo=photo,
        parse_mode='HTML',
        disable_web_page_preview=True
    )


    await message.answer_invoice(
        title=invoice_title,
        description=invoice_description,
        payload=DONATION_PAYLOAD,
        provider_token="",
        currency="XTR",
        prices=[LabeledPrice(label="Donate", amount=amount)],
        start_parameter="donate",
        reply_markup=keyboard,
    )



@router.pre_checkout_query()
async def process_pre_checkout(pre_checkout_query: types.PreCheckoutQuery):
    await pre_checkout_query.answer(ok=True)



@router.message(F.successful_payment)
async def process_successful_payment(message: types.Message):
    name = message.from_user.first_name

    data = await get_texts(DonationMessages)

    response = data.success_donate.replace('{name}', html.escape(name))
    photo = await get_image(data.image_success)



    await message.answer_photo(
        photo=photo,
        caption=response,
        parse_mode='HTML',
        disable_web_page_preview=True
    )