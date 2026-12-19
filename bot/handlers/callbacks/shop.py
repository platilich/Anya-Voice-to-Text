from aiogram import Router, F, types
from aiogram.types import CallbackQuery, InputMediaPhoto

from bot.logger import logger
from bot.keyboards.shop import build_shop_keyboard
from middlewares.filters import user_spammer

from shop.models import save_payment, update_status_payment, get_amount_when_created, get_minute_price_package
from bot_content.models import get_content, ShopTextsInvoice, ShopTextsPurchase
from users.models import add_seconds

import html



router = Router(name='shop')



@router.callback_query(F.data == 'go_shop')
async def shop(callback: CallbackQuery):
    await callback.answer()

    user_id = callback.from_user.id

    if await user_spammer(user_id):
        logger.info(f'the user has been marked as spam: {user_id}')
        return


    # --- getting other from models ---
    data = await get_content(ShopTextsInvoice)

    texts = data[0]
    image = data[1]


    text_title = texts.invoice_title
    text_description = texts.invoice_description


    # --- getting the current subscription price ---
    price_per_one_minute = await get_minute_price_package()




    # --- sending a invoice ---
    current_price = price_per_one_minute * 3
    payload = f"premium_donation_{current_price}_stars"



    # --- создание ссылки с invoice
    invoice_link = await callback.bot.create_invoice_link(
        title=text_title,
        description=text_description,
        payload=payload,
        provider_token="",
        currency="XTR",
        prices=[types.LabeledPrice(label=text_title, amount=current_price)],
    )
    # --- ---


    keyboard = await build_shop_keyboard(invoice_link)


    # --- sending a message ---
    await callback.message.edit_media(
        media=InputMediaPhoto(
            media=image,
            caption=text_description,
            parse_mode='HTML'

        ),
        reply_markup=keyboard
    )


    # --- saving invoice ---
    await save_payment(
        user_id=user_id,
        payload=payload,
        amount=current_price,
        amount_when_created=price_per_one_minute,
        currency="XTR",
        status="pending",
        telegram_payment_charge_id=None,
        provider_payment_charge_id='',
    )



# --- PreCheckoutQuery ---
@router.pre_checkout_query()
async def process_pre_checkout(pre_checkout_query: types.PreCheckoutQuery):
    # --- confirming the transaction ---
    await pre_checkout_query.answer(ok=True)

    logger.info('confirming the transaction')


# --- successful payment handler ---
@router.message(F.successful_payment)
async def process_successful_payment(message: types.Message):
    user_id = message.from_user.id
    name = message.from_user.first_name

    payment_info = message.successful_payment
    payload = payment_info.invoice_payload
    currency = payment_info.currency

    telegram_charge_id = payment_info.telegram_payment_charge_id
    provider_charge_id = payment_info.provider_payment_charge_id


    amount = int(payment_info.total_amount)


    amount_when_created = await get_amount_when_created(telegram_charge_id)

    expected_payload = f"premium_donation_{amount_when_created}_stars"


    await save_payment(
        user_id,
        payload,
        amount,
        amount_when_created=amount_when_created,
        currency=currency,
        status='verifying',
        telegram_payment_charge_id=telegram_charge_id,
        provider_payment_charge_id=provider_charge_id
    )



    if payload != expected_payload or amount != amount_when_created or currency != 'XTR':
        logger.info(f"Something is wrong with the user's payment.: {user_id}. We are got from user: {amount}, Currency: {payment_info.currency}")


        # --- if something don't correct ---
        try:
            logger.info('we write to the user that something is wrong with the payment.')

            data = await get_content(ShopTextsPurchase)
            texts = data[0]

            response = texts.failed_payment


            await message.answer(str(response))

            await update_status_payment(payload, status='review')


        except Exception as e:
            logger.error(f"couldn't send message to user: {user_id}\nerror: {e}")


        try:
            logger.info(f'refund money to user: {user_id}')

            await message.bot.refund_payment(
                user_id=user_id,
                telegram_payment_charge_id=payment_info.telegram_payment_charge_id,
            )

            await update_status_payment(payload=payload, status='refund')


        except Exception as e:
            logger.error(f'error when transferring money to user: {user_id}\nerror: {e}')




        try:
            logger.info('we write to the user that something is wrong with the payment.')

            data = await get_content(ShopTextsPurchase)
            texts = data[0]

            response = texts.refund_payment

            await message.answer(response)


        except Exception as e:
            logger.error(f"couldn't send message to user: {user_id}\nerror: {e}")



        logger.info('We refund the money')

        return


    # --- sending thanks for the purchase ---
    try:
        data = await get_content(ShopTextsPurchase)
        texts = data[0]

        response = texts.success_bought.replace('{name}', str(html.escape(name))).replace('{payment_info.total_amount}', str(payment_info.total_amount))

        await get_content(texts.image_success_purchase)
        await message.answer(response)


    except Exception as e:
        logger.error(f'failed send thanks for plus: {e}')


    logger.info(f'user ({user_id}) bought 180 seconds')

    await add_seconds(user_id, seconds=180)
    await update_status_payment(payload=payload, status='success')

    logger.info('add 180 seconds')