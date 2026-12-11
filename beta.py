import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'video_note_bot.settings')  # Замени "your_project" на имя твоего Django-проекта
import django
django.setup()



from transcription.models import add_new_key
import asyncio
from users.models import TelegramBotUser, save_or_update_user




if __name__ == '__main__':
    user_id = 8999479015
    api_key_from_gemini = 'HTJSK333'

    user, created = asyncio.run(save_or_update_user(user_id, 'Plat', 'pro'))


    asyncio.run(add_new_key(user_id, api_key_from_gemini))


