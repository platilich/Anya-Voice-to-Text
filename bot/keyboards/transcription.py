from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from bot_content.models import get_texts, TranscriptionContent



async def build_summarize_keyboard():
    data = await get_texts(TranscriptionContent)

    summarize = InlineKeyboardButton(text=str(data.summarize_button_text), callback_data="go_summarize")


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [summarize],
        ]
    )

    return keyboard