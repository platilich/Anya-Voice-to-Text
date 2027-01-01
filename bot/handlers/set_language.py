from aiogram.types import CallbackQuery, InputRichBlockButtons, InputRichBlockParagraph, InputRichMessage
from aiogram import Router, F
from logger import logger
from users.models import set_language_code

from bot_content.models.start import StartContent
from bot_content.services import get_text_message


router = Router(name='set_language')


@router.callback_query(F.data.startswith('set_'))
async def callback_lang_code(callback: CallbackQuery):
    await callback.answer()
    lang_code = callback.data.removeprefix("set_")

    logger.info('--- pressed callback handler set language ---')


    user_id = callback.from_user.id
    name = callback.from_user.first_name

    await set_language_code(user_id, lang_code)


    texts = await get_text_message(StartContent)
    txt = getattr(texts, f'start_text_{lang_code}')
    response = txt.replace('{name}', name)






    msg = InputRichMessage(
        blocks=[
            InputRichBlockParagraph(
                text='Ready'
            )
        ]
    )




    await callback.message.edit_text(
        rich_message=msg,
        parse_mode='HTML'
    )