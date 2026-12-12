from aiogram.types import CallbackQuery

from bot_content.models import DeleteAccountContent
from users.models import delete_account
from bot.utils.profile_form import profile_message
from bot.services.cutback import make_text_shorter
from bot_content.models import ProfileMessages, StartContent
from bot.keyboards.create_keyboard import profile_keyboard, home_keyboard, deleting_account_keyboard
from aiogram import Router, F, types
from bot.logger import logger
from bot.keyboards.create_keyboard import keyboard_shop, keyboard_back

from shop.models import get_minute_price_package, save_payment

from bot_content.models import get_texts, ShopTexts
import html


from transcription.models import get_user_keys


router = Router(name='callback')


# --- all callbacks ---
@router.callback_query(F.data == "summarize")
async def handler_cut_back(callback: CallbackQuery):
    message_text = str(callback.message.text)

    logger.info('got a callback summarize')

    # --- remove button ---
    await callback.message.edit_reply_markup(reply_markup=None)

    # --- answer on callback ---
    await callback.answer(cache_time=0)


    logger.info('btn summarize pressed')
    short_text = await make_text_shorter(message_text)



    await callback.message.answer(
        text=f'<blockquote>{html.escape(short_text)}</blockquote>',
        parse_mode='HTML',
        disable_web_page_preview=True

    )



@router.callback_query(F.data == "cancel")
async def handler_cancel(callback: CallbackQuery):
    logger.info('btn cancel was pressed')

    await callback.answer(cache_time=0)

    if callback.message:
        await callback.message.delete()



@router.callback_query(F.data == 'delete')
async def handler_delete(callback: CallbackQuery):
    user_id = callback.from_user.id
    name = callback.from_user.first_name

    await callback.answer(cache_time=0)


    logger.info(f'btn delete was pressed by: {user_id}')


    await delete_account(user_id)


    text = await get_texts(DeleteAccountContent)
    response = text.deleted_text.replace('{name}', str(name))

    await callback.message.answer(
        text=response,
        parse_mode='HTML'
    )




@router.callback_query(F.data == 'btn_profile')
async def handler_profile(callback: CallbackQuery):
    user_id = callback.from_user.id
    name = callback.from_user.first_name

    await callback.answer()



    logger.info('получили нажатие')

    # --- function for generating a message for /profile ---
    message_text = await profile_message(user_id, name)

    keyboard = await profile_keyboard(user_id)


    # --- path ---
    data = await get_texts(ProfileMessages)
    #image = await get_image(data.image)


    logger.info(f'текст для отображение: {message_text}')


    sent = await callback.message.edit_caption(
        #photo=image,
        caption=message_text,
        parse_mode='HTML',
        reply_markup=keyboard,
        disable_web_page_preview=True
    )





@router.callback_query(F.data == 'delete_account')
async def delete_profile(callback: CallbackQuery):
    keyboard = await deleting_account_keyboard()



    await callback.message.edit_caption(
        caption='Are you sure you want to delete the account?',
        reply_markup=keyboard

    )



@router.callback_query(F.data == 'delete_account_sure')
async def delete_account_sure(callback: CallbackQuery):
    user_id = callback.from_user.id

    await callback.message.edit_caption(
        caption='Your account has been deleted, and all Your data has been removed.'
    )

    await delete_account(user_id)




@router.callback_query(F.data == 'back')
async def home(callback: CallbackQuery):
    name = callback.from_user.first_name

    await callback.answer(cache_time=0)


    logger.critical('ПОЛУЧЛИ НАЖАТИЕ')



    data = await get_texts(StartContent)
    #instruction_image = await get_image(data.image)


    response = data.start_text.replace('{name}', html.escape(name))


    keyboard = await home_keyboard()

    logger.info('sending a message to user...')

    await callback.message.edit_caption(
        caption=response,
        #photo=instruction_image,
        parse_mode='HTML',
        reply_markup=keyboard
    )




@router.callback_query(F.data == 'shop')
async def shop(callback: CallbackQuery):
    user_id = callback.from_user.id

    await callback.answer(cache_time=0)



    # --- getting texts from models ---
    data = await get_texts(ShopTexts)


    text_title = data.invoice_title
    text_description = data.invoice_description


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


    keyboard = await keyboard_shop(invoice_link)


    # --- sending a message ---
    await callback.message.edit_caption(
        caption=text_description,
        reply_markup=keyboard,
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



@router.callback_query(F.data == 'about')
async def about(callback: CallbackQuery):
    await callback.answer(cache_time=0)

    keyboard = await keyboard_back()

    await callback.message.edit_caption(
        caption='Мы используем Gemini API\nВы можете добавлять свои ключи\n...',
        reply_markup=keyboard

    )



@router.callback_query(F.data == 'my_keys')
async def show_user_keys(callback: CallbackQuery):
    user_id = callback.from_user.id

    await callback.answer()

    keys = await get_user_keys(user_id)

    keyboard = await keyboard_back()


    show_keys = ''


    i = 1

    for key in keys:
        show_keys += f'\n{i}. {key}'
        i += 1

    await callback.message.edit_caption(
        caption=f'Ваши ключи: {show_keys}\n\nДля удаления ключа: /delete_key ваш_ключ',
        reply_markup=keyboard
    )