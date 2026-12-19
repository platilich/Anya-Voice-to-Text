from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from bot_content.models import get_content, TranscriptionContent



async def build_summarize_keyboard():
    data = await get_content(TranscriptionContent)
    texts = data[0]

    summarize = InlineKeyboardButton(text=str(texts.summarize_button_text), callback_data="go_summarize")


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [summarize],
        ]
    )

    return keyboard