from aiogram.types import RichMessageButton, InputRichMessage, InputRichBlockParagraph, InputRichBlockButtons



async def build_choice_lang_keyboard(name):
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
                text=f'Hi, {name}!\nThis is a bot for downloading videos from various websites, '
                     f'as well as creating summaries in a single click from a video or a link to a post.'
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