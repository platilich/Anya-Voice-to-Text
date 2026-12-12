from bot.handlers import start, voice, callback, shop, url, add_key, delete_key


def register_all_handlers(dp):
    dp.include_router(start.router)
    dp.include_router(voice.router)
    dp.include_router(callback.router)
    dp.include_router(shop.router)
    dp.include_router(url.router)
    dp.include_router(add_key.router)
    dp.include_router(delete_key.router)


__all__ = [
    "register_all_handlers",
    'start',
    "voice",
    'callback',
    'shop',
    'url',
    'add_key',
    'delete_key'
]