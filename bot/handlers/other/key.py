from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import CallbackQuery, Message, InputMediaPhoto
from django.template.context_processors import media

from bot_content.models import CallbackManageKey, get_content
from transcription.models import add_key, delete_key
from bot.keyboards.profile import build_back_to_profile_keyboard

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


    data = await get_content(CallbackManageKey)
    texts = data[0]
    image = data[1]

    response = texts.add_key

    prompt = await callback.message.edit_media(
        InputMediaPhoto(
            media=image,
            caption=response
        ),
        reply_markup=keyboard
    )

    await state.update_data(prompt_id=prompt.message_id)
    await callback.answer()



@router.callback_query(F.data == 'go_delete_key')
async def callback_delete_key(callback: CallbackQuery):
    await callback.answer()

    user_id = callback.from_user.id

    if await user_spammer(user_id):
        logger.info(f'the user has been marked as spam: {user_id}')
        return


    await delete_key(user_id)
    logger.info(f'{user_id} deleted his key')


    # --- getting content ---
    data = await get_content(CallbackManageKey)
    texts = data[0]
    image = data[1]


    # --- creating keyboard ---
    keyboard = await build_back_to_profile_keyboard()



    # --- sending a message ---
    await callback.message.edit_media(
        InputMediaPhoto(
            media=image,
            caption=texts.key_deleted
        ),
        reply_markup=keyboard
    )







@router.message(F.text, AddKey.waiting_for_key)
async def receive_key(message: Message, state: FSMContext):
    user_id = message.from_user.id

    if await user_spammer(user_id):
        logger.info(f'the user marked as spam: {user_id}')
        return


    key = message.text.strip()
    msg_data = await state.get_data()


    logger.info(f'user {user_id} added key')


    await add_key(user_id, key)
    await message.delete()


    data = await get_content(CallbackManageKey)
    texts = data[0]


    keyboard = await build_back_to_profile_keyboard()

    await message.bot.edit_message_caption(
        chat_id=message.chat.id,
        message_id=msg_data["prompt_id"],
        caption=texts.key_added,
        parse_mode="HTML",
        reply_markup=keyboard,
    )

    await state.clear()