from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from bot_content.models import get_title_buttons_for_keyboard, ManageDeleteAccountKeyboard



async def build_delete_account_sure_keyboard():
    buttons = await get_title_buttons_for_keyboard(ManageDeleteAccountKeyboard)

    btn_delete = InlineKeyboardButton(text=str(buttons.btn_delete), callback_data='go_delete_account_sure')
    btn_back = InlineKeyboardButton(text=str(buttons.btn_cancel), callback_data='go_back_to_profile')


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_delete],
            [btn_back]
        ]
    )


    return keyboard
