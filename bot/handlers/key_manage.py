from aiogram import Router
from aiogram.types import CallbackQuery



@router.callback_query(F.data == "add_key")
async def start_add_key(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    if await user_have_keys(callback.from_user.id):
        await callback.message.edit_caption(caption="У вас уже есть ключ")
        return


    keyboard = await keyboard_back_to_profile()

    await state.set_state(AddKey.waiting_for_key)
    prompt = await callback.message.edit_caption(
        caption="Отправьте API-ключ сообщением. Отменить можно кнопкой ниже.",
        reply_markup=keyboard,
    )
    await state.update_data(prompt_id=prompt.message_id)
    await callback.answer()




@router.message(F.text, AddKey.waiting_for_key)
async def receive_key(message: Message, state: FSMContext):
    key = message.text.strip()
    data = await state.get_data()

    #if not await validate_gemini_key(key):
        #await message.delete()
        #await message.answer("Ключ не прошёл проверку. Попробуйте ещё раз или отмените.")
        #return

    await add_new_key(message.from_user.id, key)
    await message.delete()
    #await message.bot.delete_message(message.chat.id, data["prompt_id"])
    await state.clear()

    await message.answer("Успешно добавлено")