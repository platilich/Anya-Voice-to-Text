from bot.handlers import start, profile, donate, voice, callback, shop, privacy


def register_all_handlers(dp):
    dp.include_router(start.router)
    dp.include_router(profile.router)
    dp.include_router(voice.router)
    dp.include_router(donate.router)
    dp.include_router(callback.router)
    dp.include_router(shop.router)
    dp.include_router(privacy.router)




__all__ = [
    "register_all_handlers",
    'start',
    "profile",
    "voice",
    "donate",
    'callback',
    'shop',
    'privacy'
]