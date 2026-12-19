from bot.handlers.callbacks import profile, account, shop, usage
from bot.handlers.other import home, key, url, voice


def register_all_handlers(dp):
    dp.include_router(home.router)
    dp.include_router(voice.router)
    dp.include_router(shop.router)
    dp.include_router(url.router)
    dp.include_router(usage.router)
    dp.include_router(profile.router)
    dp.include_router(account.router)
    dp.include_router(key.router)


__all__ = [
    "register_all_handlers",
    'home',
    "voice",
    'account',
    'shop',
    'url',
    'profile',
    'key',
    'usage',
]