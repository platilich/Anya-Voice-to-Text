from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message


from bot_content.models import DeleteAccountContent
from users.models import delete_account
from bot_content.models import StartContent
from bot.keyboards.create_keyboard import home_keyboard, deleting_account_keyboard, keyboard_back_to_profile
from aiogram import Router, F
from bot.logger import logger
from bot.keyboards.create_keyboard import keyboard_back

from bot_content.models import get_texts
import html


from transcription.models import get_user_keys, user_have_keys, add_new_key
from aiogram.fsm.state import State, StatesGroup



router = Router(name='callback')




class AddKey(StatesGroup):
    waiting_for_key = State()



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