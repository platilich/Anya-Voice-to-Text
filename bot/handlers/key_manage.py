from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import CallbackQuery, Message

from bot_content.models import ProfileMessages
from transcription.models import add_key, user_have_key, delete_key
from bot.keyboards.create_keyboard import keyboard_back_to_profile, profile_keyboard, get_texts, keyboard_confirmation

from logger import logger
from utils.profile_form import profile_message


router = Router(name='key_manage')



class AddKey(StatesGroup):
    waiting_for_key = State()


@router.callback_query(F.data == "add_key")
async def start_add_key(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    user_id = callback.from_user.id

    keyboard = await keyboard_back_to_profile()

    if await user_have_key(user_id):
        await callback.message.edit_caption(caption="У вас уже есть ключ", reply_markup=keyboard)
        return

    await state.set_state(AddKey.waiting_for_key)
    prompt = await callback.message.edit_caption(
        caption="Отправьте API-ключ сообщением. Отменить можно кнопкой ниже.",
        reply_markup=keyboard,
    )
    await state.update_data(prompt_id=prompt.message_id)
    await callback.answer()


@router.callback_query(F.data == 'delete_key')
async def callback_delete_key(callback: CallbackQuery):
    await callback.answer()

    user_id = callback.from_user.id
    name = callback.from_user.first_name

    await delete_key(user_id)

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


@router.message(F.text, AddKey.waiting_for_key)
async def receive_key(message: Message, state: FSMContext):
    key = message.text.strip()



    await add_key(message.from_user.id, key)
    await state.clear()


    keyboard = await keyboard_confirmation()


    await message.answer(
        text='Add this key?',
        reply_markup=keyboard


    )