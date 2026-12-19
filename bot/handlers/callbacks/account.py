from aiogram import Router, F
from aiogram.types import CallbackQuery, InputMediaPhoto

from users.models import delete_account
from bot.keyboards.account import build_delete_account_sure_keyboard
from bot.middlewares.filters import user_spammer
from bot_content.models import get_content, CallbackDeleteAccount
from logger import logger



router = Router(name='account')



# --- all callbacks ---
@router.callback_query(F.data == 'go_delete_account')
async def delete_profile(callback: CallbackQuery):
    await callback.answer()

    user_id = callback.from_user.id
    logger.info(f'a callback delete_account from: {user_id}')


    if await user_spammer(user_id) == 'spammer':
        logger.info(f'The user has been marked as spam: {user_id}')
        return


    keyboard = await build_delete_account_sure_keyboard()

    data = await get_content(CallbackDeleteAccount)
    texts = data[0]
    image = data[1]


    await callback.message.edit_media(
        InputMediaPhoto(
            media=image,
            caption=texts.deleting_account
        ),
        reply_markup=keyboard
    )



@router.callback_query(F.data == 'go_delete_account_sure')
async def delete_account_sure(callback: CallbackQuery):
    await callback.answer()

    user_id = callback.from_user.id
    logger.info(f'a callback delete_account_sure from: {user_id}')

    if await user_spammer(user_id):
        logger.info('the user has been marked as spam')
        return


    await delete_account(user_id)

    data = await get_content(CallbackDeleteAccount)
    texts = data[0]



    await callback.message.edit_caption(
        caption=texts.account_deleted,
    )

    logger.info(f'user {user_id} deleted account')