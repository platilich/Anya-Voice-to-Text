from django.db import models
from cachetools import TTLCache
from solo.models import SingletonModel
from users.models import TelegramBotUser



# Create your models here.
cache = TTLCache(maxsize=10, ttl=180)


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




class DonationTransactions(models.Model):
    user_id = models.OneToOneField(TelegramBotUser, on_delete=models.CASCADE, verbose_name='ID')
    payload = models.CharField(max_length=255, verbose_name='Payload')
    amount = models.IntegerField(verbose_name='Amount')
    currency = models.CharField(max_length=10, verbose_name='Currency')
    status = models.CharField(max_length=255, default='pending')
    telegram_payment_charge_id = models.CharField(max_length=255)
    provider_payment_charge_id = models.CharField(max_length=255)



    class Meta:
        verbose_name = 'Donation Transaction'
        verbose_name_plural = 'Donation Transactions'


    def __str__(self):
        return self.user_id




async def save_donation_payment(user_id, payload, amount, currency, status, telegram_payment_charge_id, provider_payment_charge_id):
    await DonationTransactions.objects.filter(user_id=user_id).acreate(
        payload=payload,
        amount=amount,
        currency=currency,
        status=status,
        telegram_payment_charge_id=telegram_payment_charge_id,
        provider_payment_charge_id=provider_payment_charge_id
    )



async def update_status_donation(payload, status):
    await DonationTransactions.objects.filter(payload=payload).aupdate(status=status)