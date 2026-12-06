from aiogram import F, Router
from aiogram.types import Message
from bot.keyboards.create_keyboard import create_keyboard_choice
from logger import logger
from collections import defaultdict
import asyncio
from bot.middlewares.filters import check_user
from bot_content.models import get_texts, DownloadMediaContent
from bot.utils.download_vm import get_video_size_mb
from users.models import not_enough_minutes_to_download



router = Router(name='receiving_url')
pending_urls = {}
user_locks = defaultdict(asyncio.Lock)



async def get_user_lock(user_id: int) -> asyncio.Lock:
    if user_id not in user_locks:
        user_locks[user_id] = asyncio.Lock() # --- add user into the list ---

    return user_locks[user_id]



@router.message(F.text)
async def text_handler(message: Message):
    user_id = int(message.from_user.id)
    url = str(message.text)



    data = await get_texts(DownloadMediaContent)


    logger.info(url[0:8])
    logger.info(url[8:])


    size_video = await get_video_size_mb(url)


    if size_video is None:
        await message.answer('не получилось получить доступн к данной ссылке, попробуйте что нибудь другое')
        return

    if size_video > 50:
        await message.answer('данное видео больше 50мб, больше 50мб мы не может обрабатывать')
        return


    if await not_enough_minutes_to_download(user_id, int(size_video)):
        await message.answer('у вас на балансе не достаточно количество мб для скачивания этого видео, подождите до завтра, завтра мы начислим мб')
        return


    logger.info(size_video)


    if url[0:8] != 'https://' and url[8:] is not None:
        response = data.invalid_link
        await message.answer(text=response, parse_mode='HTML')
        return


    logger.info('received url')


    if await check_user(message=message) == 'bad':
        return



    async with user_locks[user_id]:
        pending_urls[user_id] = url


        keyboard = await create_keyboard_choice()
        await message.answer(text=f"<a href='{url}'>Video</a>", parse_mode='HTML', reply_markup=keyboard)