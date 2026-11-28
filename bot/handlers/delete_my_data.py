from aiogram import Router
from aiogram.filters import Command
from bot.middlewares.filters import check_user
from bot_messages.models import get_text, PrivacyMessages
from bot.keyboards.create_keyboard import keyboard_delete_account

router = Router(name='delete_my_data')



@router.message(Command('delete_my_data'))
async def cmd_delete_my_data(message):
    if await check_user(message=message) == 'bad':
        return


    keyboard = await keyboard_delete_account()

    response = await get_text(PrivacyMessages, key='deleting_account')
    await message.answer(response, parse_mode='HTML', reply_markup=keyboard)