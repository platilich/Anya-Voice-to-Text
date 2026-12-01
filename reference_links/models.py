from django.db import models
from django.db.models import F

from solo.models import SingletonModel
from cachetools import TTLCache

from users.models import TelegramBotUser



cache = TTLCache(maxsize=4, ttl=180)



# Create your models here.
class StartMessageSettings(SingletonModel):
    image = models.ImageField(upload_to='bot/screens/', default='bot/screens/privacy.jpeg', verbose_name='The image appears when using the /start command')

    start_text = models.TextField(
        default=(
            "👋 Hi, <b>{name}</b>! I’m <b>Anya</b> 😊\n\n"
            "🔊 Voice messages and 📽️ videos, turned into text.\n\n"
            "✨ Send one my way!"
        ),

        verbose_name='Start Message Text'
    )


    start_text_invited_user = models.TextField(
        default=(
            "👋 Hi, <b>{name}</b>! I’m <b>Anya</b> 😊\n\n"
            "🔊 I’ll turn your voice messages into text;\n"
            "📽️ and transcribe your Telegram videos.\n\n"
            "🎁 You came through a friend’s link, so here are 3 bonus minutes!\n"
            "⏱️ You now have <b>6 minutes</b> to use 💛\n\n"
            "🚀 Send me a voice message or video, and I’ll get right on it! ✨"
        ),

        verbose_name='Start Message Text'
    )



    def __str__(self):
        return 'Handler /start message settings'



    class Meta:
        verbose_name = 'Handler /start message settings'
        verbose_name_plural = 'Handler /start message settings'




class InvitedBy(models.Model):
    user_id = models.OneToOneField(TelegramBotUser, verbose_name='ID', on_delete=models.CASCADE)
    count_invited = models.IntegerField(default=0, verbose_name='Count of invited user')
    invited_users = models.JSONField(verbose_name="ID's invited users")



    class Meta:
        verbose_name = 'Invited by'
        verbose_name_plural = 'Invited by'


    def __str__(self):
        return f'{self.user_id}'



async def already_was_invited(user_id, owner_url_user_id):
    user = await InvitedBy.objects.filter(user_id=owner_url_user_id).aget()
    invited_users = user.invited_users

    if user_id in invited_users:
        return True


    invited_users.append(user_id)
    await InvitedBy.objects.filter(user_id=user_id).aupdate(invited_users=invited_users)
    return False




async def increase_invited_users(user_id):
    await InvitedBy.objects.filter(user_id=user_id).aupdate(count_invited=F('count_invited') + 1)






class CountMinutes(SingletonModel):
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

    result, created = await CountMinutes.objects.aget_or_create()

    cache[key] = int(getattr(result, key))

    return int(cache[key])




class TextsReferenceLinks(SingletonModel):
    # --- for new user ---
    ref_link_success_new_user = models.TextField(
        max_length=255,
        default='✨ Enjoy 3 free minutes-you’re here thanks to a friend! ✨',
        verbose_name='Refund confirmation'

    )

    # --- for owner link ---
    ref_link_success_owner = models.TextField(
        max_length=255,
        default='✨ Your friend, {name}, followed the link! You both get 3 minutes! ✨',
        verbose_name='Refund confirmation'

    )




    def __str__(self):
        return 'Setting reference links'




    class Meta:
        verbose_name = 'Setting reference links'
        verbose_name_plural = 'Setting reference links'




async def get_texts_for_reference(key):
    if key in cache:
        return cache[key]

    result, created = await TextsReferenceLinks.objects.aget_or_create()


    cache[key] = getattr(result, key)

    return cache[key]



async def delete_data_reference(user_id):
    await TextsReferenceLinks.objects.filter(user_id=user_id).adelete()