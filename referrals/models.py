from django.db import models
from django.db.models import F

from solo.models import SingletonModel
from cachetools import TTLCache

from users.models import TelegramBotUser



cache = TTLCache(maxsize=4, ttl=180)





# Create your models here.
class ReferralInvite(models.Model):
    user_id = models.OneToOneField(TelegramBotUser, verbose_name='ID', on_delete=models.CASCADE)
    count_invited = models.IntegerField(default=0, verbose_name='Count of invited user')
    invited_users = models.JSONField(verbose_name="ID's invited users")



    class Meta:
        verbose_name = 'Invited by'
        verbose_name_plural = 'Invited by'


    def __str__(self):
        return f'{self.user_id}'




async def already_was_invited(user_id, owner_url_user_id):
    user = await ReferralInvite.objects.filter(user_id=owner_url_user_id).aget()
    invited_users = user.invited_users

    if user_id in invited_users:
        return True


    invited_users.append(user_id)
    await ReferralInvite.objects.filter(user_id=user_id).aupdate(invited_users=invited_users)
    return False




async def increase_invited_users(user_id):
    await ReferralInvite.objects.filter(user_id=user_id).aupdate(count_invited=F('count_invited') + 1)




class ReferralRewardSettings(SingletonModel):
    count_minutes_new_user = models.IntegerField(default=180, verbose_name="Number of minutes - reward for clicking on a friend's link")
    count_minutes_for_owner_link = models.IntegerField(default=360, verbose_name=f'Number of minutes - reward for inviting a friend')



    def __str__(self):
        return 'Reward for new user and inviter'



    class Meta:
        verbose_name = 'Reward for new user and inviter'
        verbose_name_plural = 'Reward for new user and inviter'




async def get_count_minutes(key):
    if key in cache:
        return cache[key]

    result, created = await ReferralRewardSettings.objects.aget_or_create()

    cache[key] = int(getattr(result, key))

    return int(cache[key])