from aiogram import F, Router
from aiogram.types import Message, FSInputFile
from logger import logger
from collections import defaultdict
import asyncio
from bot.middlewares.filters import check_user
from bot.utils.download_vm import download_external



router = Router(name='url')
pending_urls = {}
user_locks = defaultdict(asyncio.Lock)



async def get_user_lock(user_id: int) -> asyncio.Lock:
    if user_id not in user_locks:
        user_locks[user_id] = asyncio.Lock() # --- add user into the list ---

    return user_locks[user_id]



@router.message(F.text.startswith('https://'))
async def text_handler(message: Message):
    logger.info('received url')

    user_id = int(message.from_user.id)
    url = str(message.text)


    if await check_user(message=message) == 'spammer':
        logger.info(f'the user has been marked as spam: {user_id}. Handler text (startswitch https)')
        return


    async with user_locks[user_id]:
        pending_urls[user_id] = url

        path = await asyncio.to_thread(download_external, url)


        await message.answer_audio(FSInputFile(path))