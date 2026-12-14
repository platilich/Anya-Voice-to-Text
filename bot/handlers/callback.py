from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message


from bot_content.models import DeleteAccountContent
from users.models import delete_account
from bot_content.models import StartContent
from bot.keyboards.create_keyboard import home_keyboard, deleting_account_keyboard, profile_keyboard
from aiogram import Router, F
from bot.logger import logger

from bot_content.models import get_texts, ProfileMessages
import html
from bot.utils.profile_form import profile_message


router = Router(name='callback')






# --- all callbacks ---
@router.callback_query(F.data == "cancel")
async def handler_cancel(callback: CallbackQuery):
    logger.info('btn cancel was pressed')

    await callback.answer()

    if callback.message:
        await callback.message.delete()



@router.callback_query(F.data == 'delete')
async def handler_delete(callback: CallbackQuery):
    user_id = callback.from_user.id
    name = callback.from_user.first_name

    await callback.answer()


    logger.info(f'btn delete was pressed by: {user_id}')


    await delete_account(user_id)


    text = await get_texts(DeleteAccountContent)
    response = text.deleted_text.replace('{name}', str(name))

    await callback.message.answer(
        text=response,
        parse_mode='HTML'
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



@router.callback_query(F.data == 'btn_add')
async def callback_btn_add(callback: CallbackQuery):
    await callback.answer()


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



@router.callback_query(F.data == 'btn_no')
async def callback_btn_no_add(callback: CallbackQuery):
    await callback.answer()


    await callback.answer()


    await callback.message.delete()