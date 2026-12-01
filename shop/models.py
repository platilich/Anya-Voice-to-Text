from django.db import models
from django.db.models import F
from solo.models import SingletonModel
from cachetools import TTLCache

from users.models import TelegramBotUser


cache_text = TTLCache(maxsize=3, ttl=180)
cache_price = TTLCache(maxsize=1, ttl=180)



# Create your models here.
class UserSecondsBalance(models.Model):
    user_id = models.OneToOneField(TelegramBotUser, verbose_name='ID', on_delete=models.CASCADE)
    seconds_balance = models.IntegerField(default=180, verbose_name='Seconds balance')



    class Meta:
        verbose_name = 'User balances'
        verbose_name_plural = 'User balances'



    def __str__(self):
        return f'{self.user_id}'





async def spend_seconds(user_id: int, seconds: int):
    data = await UserSecondsBalance.objects.filter(user_id=user_id).aget()

    if data.seconds_balance - seconds < 0:
        return


    if seconds < 10:
        seconds = 10

    await UserSecondsBalance.objects.filter(user_id=user_id).aupdate(seconds_balance=F('seconds_balance') - seconds)



async def add_seconds(user_id: int, seconds: int):
    await UserSecondsBalance.objects.filter(user_id=user_id).aupdate(seconds_balance=F('seconds_balance') + seconds)




async def not_enough_seconds(user_id: int, seconds: int):
    data = await UserSecondsBalance.objects.filter(user_id=user_id).aget()

    if data.seconds_balance - seconds >= 0:
        return False

    return True




async def get_usage_for_profile(user_id: int): # --- for profile, formatted time ---
    user = await TelegramBotUser.objects.aget(pk=user_id)

    balance, created = await UserSecondsBalance.objects.filter(user_id=user_id).aget_or_create(user_id=user, defaults={"seconds_balance": 180})
    return balance.seconds_balance







class ShopTexts(SingletonModel):
    # texts for invoicing and successful payments
    image = models.ImageField(upload_to='bot/screens/', default='bot/screens/package_three_minutes.jpeg', verbose_name='The image appears when using the /shop command')

    invoice_title = models.TextField(
        max_length=255,
        default="Buy minute package",
        verbose_name="Invoice Title"
    )


    invoice_description = models.TextField(
        default="Buy a minute package in Ani, 3 minutes, for 7 days",
        verbose_name="Invoice Description"
    )


    success_bought = models.TextField(
        max_length=255,
        default="✨ {name}, thank you very much for your purchase! ❤️",
        verbose_name="Success Purchase Message ({name}, {payment_info.total_amount})"
    )


    failed_payment = models.TextField(
        max_length=255,
        default=(
            "⚠️ Looks like the price changed, or the payment was made in a different currency. "
            "I’ll send the money back to your account.\n\n"
            "Please get a new invoice with /get_plus."
        ),
        verbose_name='Price change or currency mismatch notice',

    )


    refund_payment = models.TextField(
        max_length=255,
        default='✅ All sorted!\nI’ve sent the money back to your account.',
        verbose_name='Refund confirmation'

    )


    def __str__(self):
        return 'Shop texts'



    class Meta:
        verbose_name = 'Shop texts'
        verbose_name_plural = 'Shop texts'




async def get_shop_text(key):
    # --- if the value is in the cache, we return it ---
    if key in cache_text:
        return cache_text[key]


    # --- getting a new value from the database ---
    result, created = await ShopTexts.objects.aget_or_create()


    # --- cached to reduce database load ---
    cache_text[key] = getattr(result, key)


    return cache_text[key]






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
    if "price" in cache_price:
        return cache_price["price"]

    # --- getting a new value from the database ---
    result, created = await ShopMinutePrice.objects.aget_or_create(
        defaults={'price': 1}
    )

    # --- cached to reduce database load ---
    cache_price["price"] = result.price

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
    result, created = await ShopStatus.objects.aget_or_create(
        defaults={'shop_turn_off': False}
    )

    return result.shop_turn_off



async def delete_data_in_shop(user_id):
    await UserSecondsBalance.objects.filter(user_id=user_id).adelete()




class Buttons(SingletonModel):
    button_buy = models.TextField(
        max_length=255,
        default="❤️ Pay",
        verbose_name='Button pay'
    )


    button_terms_title = models.TextField(
        max_length=255,
        default="📝 Terms",
        verbose_name='Button terms'
    )


    class Meta:
        verbose_name = 'Shop buttons'
        verbose_name_plural = 'Shop buttons'