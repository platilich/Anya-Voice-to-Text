from aiogram.types import callback_query, CallbackQuery, InputMediaPhoto
from aiogram import Router, F
from logger import logger
from users.models import set_language_code

router = Router(name='set_language')


@router.callback_query(F.data.startswith('set_'))
async def callback_lang_code(callback: CallbackQuery):
    await callback.answer()
    user_id = callback.from_user.id

    logger.info('полученно нажатие')

    lang_code = callback.data.removeprefix("set_")


    await set_language_code(user_id, lang_code)



    await callback.message.edit_caption(
        caption='готово'
    )