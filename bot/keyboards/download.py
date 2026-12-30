from aiogram.types import (
    InlineKeyboardMarkup, InlineKeyboardButton,
    RichMessageButton,
    InputRichBlockParagraph, InputRichBlockButtons, InputRichMessage)


async def build_keyboard_rich():
    btn_auto = RichMessageButton(
        text='💡 Auto',
        callback_data='selection_auto'
    )


    btn_720 = RichMessageButton(
        text='✨ 720p',
        callback_data='selection_720p'

    )

    btn_1080 = RichMessageButton(
        text='🚀 4K',
        callback_data='selection_2160p'
    )

    btn_mp3 = RichMessageButton(
        text='🎧 mp3',
        callback_data='selection_mp3'
    )


    btn_notes = RichMessageButton(
        text='📝 Make PDF',
        callback_data='selection_make_notes'
    )

    rich_msg = InputRichMessage(
        blocks=[
            InputRichBlockParagraph(
                text='Choice quality below 👇'
            ),

            InputRichBlockButtons(
                buttons=[btn_auto],
            ),

            InputRichBlockButtons(
                buttons=[btn_720, btn_1080]
            ),

            InputRichBlockButtons(
                buttons=[btn_mp3, btn_notes]
            )

        ]
    )


    return rich_msg




async def build_processing_keyboard(status):
    btn_cancel = RichMessageButton(
        text='✖️ Cancel',
        style='danger',
        callback_data='cancel'
    )

    rich_msg = InputRichMessage(
        blocks=[
            InputRichBlockParagraph(
                text=status
            ),

            InputRichBlockButtons(
                buttons=[btn_cancel]
            )
        ]
    )


    return rich_msg