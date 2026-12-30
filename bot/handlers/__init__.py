from bot.handlers import start, url, set_language


def register_all_handlers(dp):
    dp.include_router(start.router)
    dp.include_router(url.router)
    dp.include_router(set_language.router)


__all__ = [
    "register_all_handlers",
    'start',
    'url',
    'set_language',
]