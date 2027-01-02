from aiogram.types import RichMessageButton, InputRichMessage, InputRichBlockParagraph, InputRichBlockButtons
import html

from bot_content.services import get_text_message
from bot_content.models.start import StartContent



async def build_choice_lang_keyboard(name, lang_code):
    texts = await get_text_message(StartContent)

    response = getattr(texts, f'start_text_new_{lang_code}')
    response = response.replace('{name}', html.escape(name))


    btn_ru = RichMessageButton(
        text='🇷🇺 Продолжить на русском',
        callback_data='set_ru'
    )

    btn_sr = RichMessageButton(
        text='🇷🇸 Наставите на српском',
        callback_data='set_sr'
    )

    btn_en = RichMessageButton(
        text='🇬🇧 Continue in English',
        callback_data='set_en'
    )


    rich_message = InputRichMessage(
        blocks=[
            InputRichBlockParagraph(
                text=response.replace('{name}', html.escape(name))
            ),

            InputRichBlockButtons(
                buttons=[btn_ru]
            ),

            InputRichBlockButtons(
                buttons=[btn_sr]
            ),

            InputRichBlockButtons(
                buttons=[btn_en]
            )

        ]
    )


    return rich_message