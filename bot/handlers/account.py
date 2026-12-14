from aiogram.types import CallbackQuery
from users.models import delete_account
from bot.keyboards.account import build_delete_account_keyboard
from aiogram import Router, F


router = Router(name='account')


# --- all callbacks ---
@router.callback_query(F.data == 'delete_account')
async def delete_profile(callback: CallbackQuery):
    keyboard = await build_delete_account_keyboard()



    await callback.message.edit_caption(
        caption='Are you sure you want to delete the account?',
        reply_markup=keyboard

    )



@router.callback_query(F.data == 'delete_account_sure')
async def delete_account_sure(callback: CallbackQuery):
    user_id = callback.from_user.id

    await callback.message.edit_caption(
        caption='Your account has been deleted, and all Your data has been removed.'
    )

    await delete_account(user_id)