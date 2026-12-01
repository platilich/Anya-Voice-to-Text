from django.db import models
from solo.models import SingletonModel

# --- caching of data in RAM ---
from cachetools import TTLCache
import math


from users.models import TelegramBotUser



# --- we store the data ---
cache_antiflood = TTLCache(maxsize=1, ttl=180)
cache_users_status = TTLCache(maxsize=math.inf, ttl=60)



class Protection(SingletonModel):
    rest_time = models.DecimalField(
        max_digits=4,
        decimal_places=1,
        blank=True,
        default=2.0,
        verbose_name='Flood protection. The time of ignoring the user during spam. (Updated within 3 minutes)'
    )


    class Meta:
        verbose_name = 'Protection'
        verbose_name_plural = 'Protection'



    def __str__(self):
        return 'Protection'



async def get_rest_time():
    # --- if the value is in the cache, we return it ---
    if "rest_time" in cache_antiflood:
        return cache_antiflood["rest_time"]


    # --- getting a new value from the database ---
    result, created = await Protection.objects.aget_or_create(
        defaults={'rest_time': 2.0}
    )

    # --- cached to reduce database load ---
    cache_antiflood["rest_time"] = float(result.rest_time)

    return float(result.rest_time)




class BannedUsers(models.Model):
    user_id = models.ForeignKey(TelegramBotUser, verbose_name='ID', on_delete=models.CASCADE)
    is_banned = models.BooleanField(default=False, verbose_name='Is banned')


    class Meta:
        verbose_name = 'Banned users'


    def __str__(self):
        return f'{self.user_id}'




async def change_status_banned(user_id: int, is_banned: bool):
    await BannedUsers.objects.filter(user_id=user_id).aupdate(is_banned=is_banned)



async def user_banned(user, user_id: int):
    if f'{user_id}_status' in cache_users_status:
        return cache_users_status[f'{user_id}_status']



    banned_user, created = await BannedUsers.objects.aget_or_create(user_id=user, defaults={"is_banned": False}, )


    cache_users_status[f'{user_id}_status'] = banned_user.is_banned


    return cache_users_status[f'{user_id}_status']



async def delete_data_banned_users(user_id):
    await BannedUsers.objects.filter(user_id=user_id).adelete()