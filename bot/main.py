# --- work with paths ---
from pathlib import Path
import os
import sys

from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.client.telegram import TelegramAPIServer
from dotenv import load_dotenv



# --- adds the project folder to the top of the list of places where Python searches for modules to import ---
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

load_dotenv(BASE_DIR / ".env")
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "video_note_bot.settings")


import asyncio
import django
django.setup()

from aiogram import Bot, Dispatcher
from apscheduler.schedulers.asyncio import AsyncIOScheduler

from users.models import get_all_users, add_seconds, TelegramBotUser
from bot.handlers import register_all_handlers
from bot.logger import logger
from transcription.models import no_api_keys
from broadcast_manage.models import get_time_broadcast, broadcast_not_work
from middleware import FloodGuard



# --- get a token from .env ---
token = (os.getenv('TOKEN') or '').strip()
if not token:
    logger.error('no TOKEN in .env')


    raise SystemExit(
        "Fill in the TOKEN in the file .env\n\n"
        "Example:\n"
        "TOKEN=123456789:AAExampleTokenFromBotFather"
    )



async def broadcast_limits_updated():
    if await broadcast_not_work():
        return


    users_id = await get_all_users()


    for user_id in users_id:
        try:
            await add_seconds(user_id, seconds=180)


        except Exception as e:
            logger.error(f'failed to send a mailing list message to the user: {e}')





async def main():
    if await no_api_keys():
        raise RuntimeError('You haven’t added any API keys. First, start the server, add the Gemini API key, '
                           'and only then start the bot')




    session = AiohttpSession(
        api=TelegramAPIServer.from_base(
            base='http://telegram-bot-api:8081',
            is_local=True
        )
    )

    bot = Bot(token=token, session=session)
    dp = Dispatcher()


    dp.message.middleware(FloodGuard(delay=1))
    dp.callback_query.middleware(FloodGuard(delay=0.5))


    logger.info('bot started')


    register_all_handlers(dp)


    scheduler = AsyncIOScheduler(timezone="UTC")


    scheduled_at = await get_time_broadcast()


    scheduler.add_job(
        broadcast_limits_updated,
        trigger="cron",
        hour=scheduled_at.hour,
        minute=scheduled_at.minute,
        id="daily_minutes",
        replace_existing=True,
    )




    scheduler.start()

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())