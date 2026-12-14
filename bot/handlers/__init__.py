from bot.handlers import start, profile, voice, account, shop, url, key, account


def register_all_handlers(dp):
    dp.include_router(start.router)
    dp.include_router(voice.router)
    dp.include_router(shop.router)
    dp.include_router(url.router)
    dp.include_router(profile.router)
    dp.include_router(account.router)
    dp.include_router(key.router)


__all__ = [
    "register_all_handlers",
    'start',
    "voice",
    'account',
    'shop',
    'url',
    'profile',
    'key'
]