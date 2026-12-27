from django.db import models
from django.db.models import F
from cachetools import TTLCache
from math import inf

from bot.logger import logger

cache = TTLCache(maxsize=inf, ttl=180)


# Create your models here.
class TelegramBotUser(models.Model):
    user_id = models.BigIntegerField(unique=True, verbose_name='ID', primary_key=True)
    name = models.CharField(max_length=255, blank=True, verbose_name='Name')
    nickname = models.CharField(max_length=255, blank=True, null=True, verbose_name='Nickname')


    language_choices = [
        ('en', 'English'),
        ('ru', 'Russian'),
        ('sr', 'Serbian')
    ]

    language_code = models.CharField(max_length=2, choices=language_choices, default='en', verbose_name='Set language')
    is_banned = models.BooleanField(default=False, verbose_name='Is banned')

    seconds_balance = models.IntegerField(default=180, verbose_name='Seconds balance')
    count_recognise = models.IntegerField(default=0, verbose_name='Number of recognise voice messages into text')


    plus_status = models.BooleanField(default=False, verbose_name='Status subscription')
    plus_issued = models.DateField(null=True, verbose_name='The subscription has been issued.')
    expiration_plus = models.DateField(null=True, verbose_name='The subscription will end.')


    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Registered')


    class Meta:
        verbose_name_plural = "Telegram users"


    def __str__(self):
        return str(f'{self.name} {self.user_id}')




async def save_or_update_user(user_id: int, name: str, nickname: str):
    user, created = await TelegramBotUser.objects.aupdate_or_create(
            user_id=user_id,
            defaults={
                'name': name,
                'nickname': nickname
            }
        )


    return user, created



async def get_data_user(user_id):
    result = []

    async for row in TelegramBotUser.objects.filter(user_id=user_id).values():
        result.append(row)

    return result



async def get_all_users():
    return [user_id async for user_id in TelegramBotUser.objects.values_list("user_id", flat=True)]





# --- manage account ---
async def change_status_banned(user_id: int, is_banned: bool):
    await TelegramBotUser.objects.filter(user_id=user_id).aupdate(is_banned=is_banned)


async def user_banned(user_id: int):
    if f'{user_id}_status' in cache:
        return cache[f'{user_id}_status']

    banned_user, created = await TelegramBotUser.objects.aget_or_create(user_id=user_id, defaults={"is_banned": False},)
    cache[f'{user_id}_status'] = banned_user.is_banned

    return cache[f'{user_id}_status']


async def delete_account(user_id):
    await TelegramBotUser.objects.filter(user_id=user_id).adelete()



# --- manage statistic (seconds_balance, count_recognise) ---
async def spend_seconds(user_id: int, seconds: int):
    data = await TelegramBotUser.objects.filter(user_id=user_id).aget()

    if seconds < 10:
        seconds = 10


    if data.seconds_balance - seconds < 0:
        return


    await TelegramBotUser.objects.filter(user_id=user_id).aupdate(seconds_balance=F('seconds_balance') - seconds)
    await TelegramBotUser.objects.filter(user_id=user_id).aupdate(count_recognise=F('count_recognise') + 1)



async def add_seconds(user_id: int, seconds: int):
    if seconds < 10:
        seconds = 10

    await TelegramBotUser.objects.filter(user_id=user_id).aupdate(seconds_balance=F('seconds_balance') + seconds)


async def return_seconds(user_id: int, seconds: int):
    if seconds < 10:
        seconds = 10

    await TelegramBotUser.objects.filter(user_id=user_id).aupdate(seconds_balance=F('seconds_balance') + seconds)
    await TelegramBotUser.objects.filter(user_id=user_id).aupdate(seconds_balance=F('count_recognise') - 1)



async def not_enough_seconds(user_id: int, seconds: int):
    data = await TelegramBotUser.objects.filter(user_id=user_id).aget()

    logger.info(f'--- balance user: {data.seconds_balance} ---')
    logger.info(f'--- duration voice message: {seconds} ---')

    if data.seconds_balance - seconds < 0:
        return True

    return False




async def get_usage_for_profile(user_id: int): # --- for profile, formatted time ---
    user, created = await TelegramBotUser.objects.aget_or_create(
        user_id=user_id,
        defaults={'seconds_balance': 180}
    )

    minutes, seconds = divmod(user.seconds_balance, 60)
    time_str = f"{minutes:02}:{seconds:02}"

    return time_str




# --- manage language ---
async def set_language_code(user_id, lang_code):
    await TelegramBotUser.objects.filter(user_id=user_id).aupdate(language_code=lang_code)



async def get_language_code(user_id):
    user_data = await TelegramBotUser.objects.filter(user_id=user_id).aget()

    logger.info(f'user data: {user_data}')
    return user_data.language_code




async def user_dont_added_link_in_bio(user_id, bio):
    logger.info(f'=== user: {user_id} | bio: {bio} ===')
    url = f'https://t.me/anya_voice_to_text_bot?start={user_id}'

    data = await TelegramBotUser.objects.filter(user_id=user_id).aget()

    if data.count_recognise < 3 or str(url) in str(bio):
        return False


    return True