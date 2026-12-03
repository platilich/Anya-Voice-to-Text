from aiogram import F, Router
from aiogram.types import Message
from bot.keyboards.create_keyboard import create_keyboard_choice
from logger import logger

router = Router(name='receiving_url')

pending_urls = {}


@router.message(F.text)
async def text_handler(message: Message):
    user_id = message.from_user.id
    url = message.text

    logger.info('received url')

    pending_urls[user_id] = url

    await message.answer('--- received ---')

    keyboard = await create_keyboard_choice()


    await message.answer(text='Choice:', reply_markup=keyboard)