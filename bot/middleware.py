from typing import Any, Awaitable, Callable, Dict
from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, User
from cachetools import TTLCache
from users.models import user_banned


class FloodGuard(BaseMiddleware):
    def __init__(self, delay = 1):
        self.cache = TTLCache(maxsize=10000, ttl=delay)



    async def __call__(self,
                       handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
                       event: TelegramObject, data: Dict[str, Any]) -> Any:

        user: User | None = data.get('event_from_user')


        user_id = user.id

        if user is not None:
            if user_id in self.cache:
                return

            if await user_banned(user_id):
                return


            self.cache[user.id] = True





        return await handler(event, data)