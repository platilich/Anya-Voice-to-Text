from bot.handlers import start, profile, voice, callback, shop, url, privacy


def register_all_handlers(dp):
    dp.include_router(start.router)
    dp.include_router(voice.router)
    dp.include_router(callback.router)
    dp.include_router(shop.router)
    dp.include_router(url.router)
    dp.include_router(profile.router)
    dp.include_router(privacy.router)


__all__ = [
    "register_all_handlers",
    'start',
    "voice",
    'callback',
    'shop',
    'url',
    'profile',
    'privacy'
]