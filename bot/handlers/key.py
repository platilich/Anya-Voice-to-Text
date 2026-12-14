from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import CallbackQuery, Message

from bot_content.models import ProfileMessages
from transcription.models import add_key, delete_key
from bot.keyboards.profile import build_profile_keyboard, build_back_to_profile_keyboard
from bot_content.models import get_texts

from utils.profile_form import profile_message
from bot.middlewares.filters import user_spammer
from logger import logger

router = Router(name='key')



class AddKey(StatesGroup):
    waiting_for_key = State()


@router.callback_query(F.data == "go_add_key")
async def start_add_key(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id

    await callback.answer()


    if await user_spammer(user_id):
        logger.info(f'the user has been marked as spam: {user_id}')
        return



    keyboard = await build_back_to_profile_keyboard()

    await state.set_state(AddKey.waiting_for_key)

    prompt = await callback.message.edit_caption(
        caption="Отправьте API-ключ сообщением. Отменить можно кнопкой ниже.",
        reply_markup=keyboard,
    )

    await state.update_data(prompt_id=prompt.message_id)
    await callback.answer()



@router.callback_query(F.data == 'go_delete_key')
async def callback_delete_key(callback: CallbackQuery):
    await callback.answer()

    user_id = callback.from_user.id
    name = callback.from_user.first_name

    if await user_spammer(user_id):
        logger.info(f'the user has been marked as spam: {user_id}')
        return


    logger.info(f'user: {user_id} deleted key')



    await delete_key(user_id)

    message_text = await profile_message(user_id, name)

    keyboard = await build_profile_keyboard(user_id)

    # --- path ---
    data = await get_texts(ProfileMessages)
    #image = await get_image(data.image)


    sent = await callback.message.edit_caption(
        #photo=image,
        caption=message_text,
        parse_mode='HTML',
        reply_markup=keyboard,
        disable_web_page_preview=True
    )



@router.message(F.text, AddKey.waiting_for_key)
async def receive_key(message: Message, state: FSMContext):
    user_id = message.from_user.id

    if await user_spammer(user_id):
        logger.info(f'the user marked as spam: {user_id}')
        return


    key = message.text.strip()
    data = await state.get_data()


    logger.info(f'user {user_id} added key')


    await add_key(user_id, key)
    await message.delete()


    keyboard = await build_back_to_profile_keyboard()


    await message.bot.edit_message_caption(
        chat_id=message.chat.id,
        message_id=data["prompt_id"],
        caption=f"<b>Ключ успешно добавлен</b>",
        parse_mode="HTML",
        reply_markup=keyboard,
    )

    await state.clear()