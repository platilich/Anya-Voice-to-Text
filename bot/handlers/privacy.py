from aiogram import Router, F
from aiogram.types import CallbackQuery

from bot.keyboards.create_keyboard import keyboard_privacy


router = Router(name='privacy')



@router.callback_query(F.data == 'privacy')
async def about(callback: CallbackQuery):
    await callback.answer()

    keyboard = await keyboard_privacy()

    await callback.message.edit_caption(
        caption='Мы используем Gemini API\nВы можете добавлять свои ключи\n...',
        reply_markup=keyboard

    )