from django.db import models
from solo.models import SingletonModel


from cachetools import TTLCache



cache_messages = TTLCache(maxsize=100, ttl=180)




class ProfileMessages(SingletonModel):
    """Texts for user profile header and stats"""

    image = models.ImageField(upload_to='bot/screens/', default='bot/screens/profile.jpeg', verbose_name='The image appears when using the /profile command')

    header = models.TextField(
        max_length=255,
        default="👋 Hey <b>{name}</b>! Here’s everything I know about your stats so far 🎯\n",
        verbose_name='Header ({name})'
    )

    statistic = models.TextField(
        max_length=255,
        default="🎙️ Total items I’ve recognized for you: <b>{recognised}</b> ✨",
        verbose_name='Recognized count recognised'
    )


    left_seconds = models.TextField(
        max_length=255,
        default='🕓 Balance: {left_seconds} seconds',
        verbose_name='How much minutes used'
    )


    about_limits = models.TextField(
        max_length=255,
        default='⏳ 3 minutes are added every 24 hours',
        verbose_name='About limit'
    )


    text_suggest_invite_friend = models.TextField(
        max_length=255,
        default='🎁 You can get a 3 minutes!\n📋 Just tap the button below and send it to a friend.',
        verbose_name='Suggest invite friend'
    )




    def __str__(self):
        return 'Profile Texts'


    class Meta:
        verbose_name = 'Profile Message'
        verbose_name_plural = 'Profile Messages'



class Button(SingletonModel):
    button_copy_title = models.TextField(
        max_length=255,
        default='❤️ Copy',
        verbose_name='The name of copy button in the profile'
    )


    def __str__(self):
        return 'Button copy'


    class Meta:
        verbose_name = 'Button copy'
        verbose_name_plural = 'Button copy'



async def get_text(key):
    if key in cache_messages:
        return cache_messages[key]

    text, created = await ProfileMessages.objects.aget_or_create(
        defaults={
            'header': "👋 Hey <b>{name}</b>! Here’s everything I know about your stats so far 🎯\n",
            'statistic': "🎙️ Total items I’ve recognized for you: <b>{recognised}</b> ✨",
            'left_seconds': '🕓 Balance: {left_seconds} seconds',
            'about_limits': '⏳ 3 minutes are added every 24 hours',
            'text_suggest_invite_friend': '🎁 You can get a 3 minutes!\n📋 Just tap the button below and send it to a friend.'
        }
    )



    cache_messages[key] = getattr(text, key)

    return cache_messages[key]