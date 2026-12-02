from django.db import models
from cachetools import TTLCache
from solo.models import SingletonModel



# Create your models here.
cache= TTLCache(maxsize=10, ttl=180)


class DonatePrice(SingletonModel):
    price = models.IntegerField(
        blank=True,
        default=1,
        verbose_name='Donate Price. (Updated within 3 minutes)'
    )


    class Meta:
        verbose_name_plural = 'Donate price'


    def __str__(self):
        return 'Donate price'




async def get_donation_price():
    # --- if the value is in the cache, we return it ---
    if "price" in cache:
        return cache["price"]


    # --- getting a new value from the database ---
    result, created = await DonatePrice.objects.aget_or_create(
        defaults={'price': 1}
    )


    # --- cached to reduce database load ---
    cache["price"] = result.price

    return result.price