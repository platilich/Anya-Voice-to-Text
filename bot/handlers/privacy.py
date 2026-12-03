from aiogram import Router
from aiogram.filters import Command
from bot.middlewares.filters import check_user
from bot_content.models import PrivacyContent, get_texts


router = Router(name='command_privacy')


@router.message(Command('privacy'))
async def cmd_privacy(message):
    if await check_user(message=message) == 'bad':
        return


    data = await get_texts(PrivacyContent)
    response = data.about_privacy

    await message.answer(response, parse_mode='HTML')