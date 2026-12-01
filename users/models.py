from django.db import models
from django.db.models import F
from solo.models import SingletonModel


# Create your models here.
class TelegramBotUser(models.Model):
    user_id = models.BigIntegerField(unique=True, verbose_name='ID', primary_key=True)
    name = models.CharField(max_length=255, blank=True, verbose_name='Name')
    nickname = models.CharField(max_length=255, blank=True, null=True, verbose_name='Nickname')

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






class AccountActionMessages(SingletonModel):
    about_privacy = models.TextField(
        max_length=500,
        default=(
            '<b>Privacy</b>\n'
            'Voice and video messages are processed for speech recognition.\n'
            'Audio data is sent to the Gemini API for processing.\n\n'
            '<b>Data we store:</b> user ID, name, username, recognition count, '
            'seconds balance, number of invited users, account creation date, '
            'and ban status.\n\n'
            'Voice and video messages are not stored on our server; they are '
            'deleted after processing.\n\n'
            'Google’s processing of data is governed by Google’s Privacy Policy.'
        ),
    verbose_name='About the privacy of the bot, what data we store, etc'
    )


    deleting_account = models.TextField(
        max_length=500,
        default='💔 Are you sure? What do you want to <b>delete your account</b>?',
        verbose_name='Text for the message deleting the account'

    )

    deleted_account = models.TextField(
        max_length=500,
        default='{name}, bye! Thanks for being with me...\n<b>All data about you has been deleted.</b>\nIf you change your mind, come back!',
        verbose_name='Message when deleting an account'
    )



    class Meta:
        verbose_name = 'Account Actions Messages'
        verbose_name_plural = 'Account Actions Messages'


    def __str__(self):
        return 'Account Actions Messages'




class Buttons(SingletonModel):
    button_cancel = models.TextField(
        max_length=255,
        default='✅ Cancel'
    )


    button_delete = models.TextField(
        max_length=255,
        default='💔 Delete'
    )


    class Meta:
        verbose_name = 'Deleting account buttons'
        verbose_name_plural = 'Deleting account buttons'