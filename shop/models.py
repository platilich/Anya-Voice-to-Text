from django.db import models
from solo.models import SingletonModel
from cachetools import TTLCache

from users.models import TelegramBotUser


cache = TTLCache(maxsize=5, ttl=180)



# Create your models here.
class ShopMinutePrice(SingletonModel):
    price = models.IntegerField(
        blank=True,
        default=1,
        verbose_name='Price per minute in Stars (updated within 3 minutes)'
    )


    class Meta:
        verbose_name_plural = 'Minute price per minute'


    def __str__(self):
        return 'Minute price per minute'



async def get_minute_price_per_minute():
    # --- if the value is in the cache, we return it ---
    if "price" in cache:
        return cache["price"]

    # --- getting a new value from the database ---
    result, created = await ShopMinutePrice.objects.aget_or_create(
        defaults={'price': 1}
    )

    # --- cached to reduce database load ---
    cache["price"] = result.price

    return result.price




class ShopStatus(SingletonModel):
    shop_turn_off = models.BooleanField(
        default=True,
        verbose_name='Turn off shop'
    )

    class Meta:
        verbose_name = 'Shop status'
        verbose_name_plural = 'Shop status'


    def __str__(self):
        return 'Shop status'



async def shop_not_work():
    # --- getting a new value from the database ---
    if 'shop_status' in cache:
        return cache['shop_status']

    result, created = await ShopStatus.objects.aget_or_create(
        defaults={'shop_turn_off': False}
    )

    cache['shop_status'] = result.shop_turn_off

    return cache['shop_status']