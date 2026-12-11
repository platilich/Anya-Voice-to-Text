from aiogram.types import CallbackQuery, FSInputFile

from bot_content.models import DeleteAccountContent, DownloadMediaContent
from users.models import delete_account
from bot.utils.profile_form import profile_message
from bot.services.cutback import make_text_shorter
from bot.utils.download_vm import download_external
from bot.handlers.url import pending_urls
from bot.utils.cleanup import remove_temp_files
import os
from bot.utils.uploader_img import get_image, cache_image_id
from bot_content.models import ProfileMessages, StartContent
from bot.keyboards.create_keyboard import profile_keyboard, home_keyboard, deleting_account_keyboard
from aiogram import Router, F, types
from bot.logger import logger
from bot.keyboards.create_keyboard import keyboard_shop, keyboard_back
from bot.utils.uploader_img import get_image

from shop.models import (get_minute_price_package, save_payment,
    update_status_payment)

from bot_content.models import get_texts, ShopTexts

import html
import asyncio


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
    image_shop = data.image_invoice


    # --- getting the current subscription price ---
    price_per_one_minute = await get_minute_price_package()


    # --- sending a photo ---
    #photo = await get_image(image_shop)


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
        #photo=photo,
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


@router.callback_query(F.data.startswith("selection_"))
async def quality_selected(callback: CallbackQuery):
    logger.info('got callback touch')

    await callback.answer(cache_time=0)





    # --- getting texts ---
    data = await get_texts(DownloadMediaContent)

    downloading_text = data.downloading_content_text
    downloaded_content_text = data.downloaded_content_text
    quality_is_not_available_text = data.quality_is_not_available
    something_went_wrong_text = data.error_text


    # --- getting url from list ---
    url = pending_urls.pop(callback.from_user.id, None)
    height = callback.data.removeprefix("selection_").removesuffix("p")


    # --- sending a status of downloading ---
    await callback.message.delete() # --- removing the quality selection ---
    status = await callback.message.answer(downloading_text, parse_mode='HTML')


    path = None

    try:
        # --- we send the download in a separate stream ---
        path, video_width, video_height = await asyncio.to_thread(download_external, url, height)


        if path == 'error':
            await status.edit_text(something_went_wrong_text, parse_mode='HTML')
            return


        if path == 'This quality is not available.':
            await status.edit_text(quality_is_not_available_text, parse_mode='HTML')
            return



        size_bytes = os.path.getsize(path)
        logger.info(f"size: {size_bytes / 1_000_000:.1f} MB")

        """
        if size_bytes > 50_000_000:
            await callback.message.answer('Файл слишком большой мы не может отправить по Telegram')
            return
        """

        # --- if audio, send like audio ---
        if height == 'mp3':
            await callback.message.answer_audio(FSInputFile(path))


        # --- send like video ---
        else:
            response = downloaded_content_text.replace('(height)', height)

            await callback.message.send_vodeo(
                FSInputFile(path),
                width=video_width,
                height=video_height,
                caption=response,
                parse_mode='HTML')



        await status.delete()



    except Exception as e:
        await status.edit_text(something_went_wrong_text, parse_mode='HTML')
        logger.error(e)


    finally:
        if path is not None:
            remove_temp_files([path])