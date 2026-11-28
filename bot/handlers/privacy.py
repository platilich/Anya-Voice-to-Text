import html

from aiogram import Router
from aiogram.filters import Command
from bot.middlewares.filters import check_user
from bot_messages.models import PrivacyMessages, get_text


router = Router(name='command_privacy')



@router.message(Command('privacy'))
async def cmd_privacy(message):
    if await check_user(message=message) == 'bad':
        return


    response = await get_text(PrivacyMessages, 'about_privacy')
    await message.answer(response, parse_mode='HTML')