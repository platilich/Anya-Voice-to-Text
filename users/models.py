from django.db import models
from django.db.models import F
from solo.models import SingletonModel
from cachetools import TTLCache
from math import inf


cache = TTLCache(maxsize=inf, ttl=180)


# Create your models here.
class TelegramBotUser(models.Model):
    user_id = models.BigIntegerField(unique=True, verbose_name='ID', primary_key=True)
    name = models.CharField(max_length=255, blank=True, verbose_name='Name')
    nickname = models.CharField(max_length=255, blank=True, null=True, verbose_name='Nickname')

    is_banned = models.BooleanField(default=False, verbose_name='Is banned')

    seconds_balance = models.IntegerField(default=180, verbose_name='Seconds balance') # up to 600 seconds
    balance_download = models.IntegerField(default=180, verbose_name='The number of minutes of video a person can download in a day.')
    count_recognise = models.PositiveIntegerField(default=0, verbose_name='Number of recognise voice messages into text')

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Registered')


    class Meta:
        verbose_name_plural = "Telegram users"


    def __str__(self):
        return f"{self.name} {self.user_id}"




async def save_or_update_user(user_id: int, name: str, nickname: str):
    user, created = await TelegramBotUser.objects.aupdate_or_create(
            user_id=user_id,
            defaults={
                'name': name,
                'nickname': nickname
            }
        )


    return user, created



async def increase_count_recognise(user_id: int):
    await TelegramBotUser.objects.filter(user_id=user_id).aupdate(count_recognise=F('count_recognise') + 1)



async def get_statistic(user_id: int):
    user_data = await TelegramBotUser.objects.filter(user_id=user_id).aget()

    return user_data.count_recognise



async def get_all_users():
    return [user_id async for user_id in TelegramBotUser.objects.values_list("user_id", flat=True)]



async def delete_account(user_id):
    await TelegramBotUser.objects.filter(user_id=user_id).adelete()



async def change_status_banned(user_id: int, is_banned: bool):
    await TelegramBotUser.objects.filter(user_id=user_id).aupdate(is_banned=is_banned)



async def user_banned(user_id: int):
    if f'{user_id}_status' in cache:
        return cache[f'{user_id}_status']



    banned_user, created = await TelegramBotUser.objects.aget_or_create(user_id=user_id, defaults={"is_banned": False}, )


    cache[f'{user_id}_status'] = banned_user.is_banned


    return cache[f'{user_id}_status']



async def spend_seconds(user_id: int, seconds: int):
    data = await TelegramBotUser.objects.filter(user_id=user_id).aget()

    if seconds < 10:
        seconds = 10


    if data.seconds_balance - seconds < 0:
        return


    await TelegramBotUser.objects.filter(user_id=user_id).aupdate(seconds_balance=F('seconds_balance') - seconds)



async def add_seconds(user_id: int, seconds: int):
    await TelegramBotUser.objects.filter(user_id=user_id).aupdate(seconds_balance=F('seconds_balance') + seconds)




async def not_enough_seconds(user_id: int, seconds: int):
    data = await TelegramBotUser.objects.filter(user_id=user_id).aget()

    if data.seconds_balance - seconds >= 0:
        return False

    return True




async def get_usage_for_profile(user_id: int): # --- for profile, formatted time ---
    balance, created = await TelegramBotUser.objects.filter(user_id=user_id).aget_or_create(user_id=user_id, defaults={"seconds_balance": 180})
    return balance.seconds_balance



# --- limits_download ---
async def get_balance_download_for_profile(user_id: int):
    data = await TelegramBotUser.objects.filter(user_id=user_id).aget()

    hours = data.balance_download // 60
    minutes = data.balance_download // 60

    return f'{hours}:{minutes}'



async def not_enough_minutes_to_download(user_id: int, duration_video):
    data = await TelegramBotUser.objects.filter(user_id=user_id).aget()
    user_have_minutes = data.balance_download

    if (user_have_minutes - duration_video) == 0:
        return True

    return False



async def spend_limit(user_id: int, duration_video: int):
    await TelegramBotUser.objects.filter(user_id=user_id).aupdate(balance_download=F('balance_download') - duration_video)