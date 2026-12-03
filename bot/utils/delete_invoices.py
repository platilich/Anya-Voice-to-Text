async def delete(message, msgs):
    for msg in msgs:
        try:
            await message.bot.delete_message(
                chat_id=msg.chat.id,
                message_id=msg.message_id,
            )

        except Exception:
            pass