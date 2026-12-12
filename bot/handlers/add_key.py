from aiogram import Router, types
from aiogram.filters import Command, CommandObject

from bot.middlewares.filters import check_user
from transcription.models import add_new_key

from logger import logger

router = Router(name='add_key')



@router.message(Command('add_key'))
async def handler_adding_key(message: types.Message, command: CommandObject):
    logger.info('got a command /add_key')


    user_id = message.from_user.id
    item = command.args




    status_user = await check_user(message=message)


    if status_user == 'spammer':
        logger.info('user is spammer, ignore)')
        return



    logger.info('добавлен ключ')


    await add_new_key(user_id, item)

    await message.delete()


    await message.answer('Успешно, добавлен! Вы можете управлять своми ключами в профиле')