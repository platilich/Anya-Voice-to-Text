from bot.handlers import start, voice, url, set_language


def register_all_handlers(dp):
    dp.include_router(start.router)
    dp.include_router(voice.router)
    dp.include_router(url.router)
    dp.include_router(set_language.router)


__all__ = [
    "register_all_handlers",
    'start',
    "voice",
    'url',
    'set_language'
]