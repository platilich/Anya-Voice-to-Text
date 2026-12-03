from aiogram import Router, F
from aiogram.types import CallbackQuery

from bot_content.models import DeleteAccountContent, get_texts
from users.models import delete_account
from bot.services.cutback import make_text_shorter
from bot.logger import logger
import html



router = Router(name='callback')



@router.callback_query(F.data == "summarize")
async def handler_cut_back(callback: CallbackQuery):
    message_text = str(callback.message.text)

    logger.info('got a callback summarize')

    # --- remove button ---
    await callback.message.edit_reply_markup(reply_markup=None)

    # --- answer on callback ---
    await callback.answer()


    logger.info('btn summarize pressed')
    short_text = await make_text_shorter(message_text)



    await callback.message.answer(
        text=f'<blockquote>{html.escape(short_text)}</blockquote>',
        parse_mode='HTML',
        disable_web_page_preview=True

    )



@router.callback_query(F.data == "cancel")
async def handler_cancel(callback: CallbackQuery):
    await callback.answer()


    logger.info('btn cancel was pressed')


    if callback.message:
        await callback.message.delete()




@router.callback_query(F.data == 'delete')
async def handler_delete(callback: CallbackQuery):
    user_id = callback.from_user.id
    name = callback.from_user.first_name

    logger.info('btn delete was pressed')


    await callback.answer()

    logger.info(user_id)
    await delete_account(user_id)


    text = await get_texts(DeleteAccountContent)

    response = text.deleted_text.replace('{name}', str(name))


    await callback.message.answer(
        text=response,
        parse_mode='HTML'
    )
