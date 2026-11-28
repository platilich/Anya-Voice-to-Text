from django.db import models
from django.db.models import F



# Create your models here.
class TelegramUser(models.Model):
    user_id = models.BigIntegerField(unique=True, verbose_name='ID', primary_key=True)
    name = models.CharField(max_length=255, blank=True, verbose_name='Name')
    nickname = models.CharField(max_length=255, blank=True, null=True, verbose_name='Nickname')

    count_recognise = models.PositiveIntegerField(default=0, verbose_name='Number of recognise voice messages into text')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Registered')


    class Meta:
        verbose_name_plural = "Telegram users"


    def __str__(self):
        return f"{self.name} ({self.user_id})"



async def save_or_update_user(user_id: int, name: str, nickname: str):
    user, created = await TelegramUser.objects.aupdate_or_create(
            user_id=user_id,
            defaults={
                'name': name,
                'nickname': nickname
            }
        )


    return user, created



async def increase_count_recognise(user_id: int):
    await TelegramUser.objects.filter(user_id=user_id).aupdate(count_recognise=F('count_recognise') + 1)



async def get_statistic(user_id: int):
    user_data = await TelegramUser.objects.filter(user_id=user_id).aget()

    return user_data.count_recognise



async def get_all_users():
    return [user_id async for user_id in TelegramUser.objects.values_list("user_id", flat=True)]



async def delete_account(user_id):
    await TelegramUser.objects.filter(user_id=user_id).adelete()