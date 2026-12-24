from django.db import models
from solo.models import SingletonModel
from cachetools import TTLCache

from users.models import TelegramBotUser


cache = TTLCache(maxsize=5, ttl=180)



# Create your models here.
class ShopMinutePrice(SingletonModel):
    package_lite = models.IntegerField(
        default=3,
        verbose_name='Price for package with 3 minutes'
    )

    package_standard = models.IntegerField(
        default='6',
        verbose_name='Price for package with 6 minutes'
    )

    package_pro = models.IntegerField(
        default='9',
        verbose_name='Price for package with 9 minutes'
    )


    class Meta:
        verbose_name_plural = 'Minute price per minute'


    def __str__(self):
        return 'Minute price per minute'



async def get_price_packages():
    # --- if the value is in the cache, we return it ---
    if "packages" in cache:
        return cache["packages"]

    # --- getting a new value from the database ---
    result, created = await ShopMinutePrice.objects.aget_or_create()

    # --- cached to reduce database load ---
    cache["packages"] = result

    return result



# --- shop status ---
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


# --- payment history ---
class Payments(models.Model):
    telegram_payment_charge_id = models.CharField(null=True, max_length=255, unique=True)
    provider_payment_charge_id = models.CharField(max_length=255)

    user_id = models.ForeignKey(TelegramBotUser, on_delete=models.CASCADE, verbose_name='ID')
    payload = models.CharField(max_length=255, verbose_name='Payload')
    amount = models.IntegerField(verbose_name='Amount')
    amount_when_created = models.IntegerField(verbose_name='The amount that was specified when creating the invoice')
    currency = models.CharField(max_length=10, verbose_name='Currency')
    status = models.CharField(max_length=255, default='pending')

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Invoice creation date')




    def __str__(self):
        return str(self.user_id)


# --- saving payment ---
async def save_payment(user_id, payload, amount, amount_when_created, currency, status, telegram_payment_charge_id, provider_payment_charge_id):
    await Payments.objects.acreate(
        user_id_id=user_id,
        payload=payload,
        amount=amount,
        amount_when_created=amount_when_created,
        currency=currency,
        status=status,
        telegram_payment_charge_id=telegram_payment_charge_id,
        provider_payment_charge_id=provider_payment_charge_id
    )


# --- updating status v
async def update_status_payment(payload, status):
    await Payments.objects.filter(payload=payload).aupdate(status=status)


async def get_amount_when_created(telegram_payment_charge_id):
    data = await Payments.objects.filter(telegram_payment_charge_id=telegram_payment_charge_id).aget()
    return data.amount_when_created