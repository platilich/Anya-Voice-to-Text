from aiogram import F, Router
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext


from bot_content.models import get_texts, ProfileMessages
from keyboards.create_keyboard import profile_keyboard
from transcription.models import user_have_key

from logger import logger
from utils.profile_form import profile_message


router = Router(name='profile')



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




@router.callback_query(F.data == 'btn_back_to_profile')
async def back_to_profile(callback: CallbackQuery, state: FSMContext):
    await handler_profile(callback)
    await state.clear()
    await callback.answer()