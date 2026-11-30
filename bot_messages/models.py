from django.db import models
from solo.models import SingletonModel
from bot.logger import logger


from cachetools import TTLCache



cache_messages = TTLCache(maxsize=100, ttl=180)




class BaseSingletonMessage(SingletonModel):
    """Base class for all single models with texts,
        to automatically support asynchronous field retrieval.
    """

    @classmethod
    async def get_message_text(cls, field_name: str, **kwargs) -> str:
        # aget_or_create — асинхронный метод Django ORM для получения или создания записи
        config, created = await cls.objects.aget_or_create(pk=1)

        if created:
            logger.info(f'created {cls.__name__} in db')

        if not hasattr(config, field_name):
            logger.info(f'no field {field_name} | {cls.__name__}')
            raise AttributeError(f"{cls.__name__} has no field '{field_name}'")

        value = getattr(config, field_name)

        if not value:
            logger.info(f'empty text {field_name} | {cls.__name__}')

        # подставляем переменные ({name}, {recognised} и т. д.), если они переданы
        if not kwargs:
            return value

        try:
            return value.format(**kwargs)


        except Exception as e:
            logger.info(f'failed format {field_name} | {cls.__name__}: {e}')
            raise


    class Meta:
        abstract = True



class StartMessageSettings(BaseSingletonMessage):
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






class ProfileMessages(BaseSingletonMessage):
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



class LimitMessages(BaseSingletonMessage):
    # texts for hourly limit refresh timers
    image = models.ImageField(upload_to='bot/screens/', default='bot/screens/limits.jpeg', verbose_name='The image appears when using the /limits command')

    limit = models.TextField(
        max_length=255,
        default=(
            "👋 Hey, {name}!\n"
            "⏰ The limits will be updated at 9 UTC\n\n"
            "⭐ Need more right now? Invite a friend who's new to the bot! click the button below and send it to a friend, let him click start.\n\n"
            "✨ You'll get 6 minutes, and he'll get 3 minutes."
        ),
        verbose_name="Daily usage limit reached"
    )


    too_long = models.TextField(
        max_length=255,
        default="⌛ Oof, that’s a marathon! 🙈 My servers can’t handle >15 min. Keep it short, please? ✨",
        verbose_name='A message telling you that the voice message is too long'
    )


    def __str__(self):
        return 'Limit Texts'



    class Meta:
        verbose_name = 'Limit Text'
        verbose_name_plural = 'Limit Texts'





class Buttons(BaseSingletonMessage):
    button_summarize_title = models.TextField(
        max_length=255,
        default='✨ Summarize',
        verbose_name='The name of the summary button (shorten the text, for voice messages where there are > 50 words)'
    )


    button_copy_title = models.TextField(
        max_length=255,
        default='❤️ Copy',
        verbose_name='The name of copy button in the profile'
    )


    button_gift_one_star = models.TextField(
        max_length=255,
        default="❤️ Gift 1 ⭐",
        verbose_name='Gift btn'
    )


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



    button_cancel = models.TextField(
        max_length=255,
        default='✅ Cancel'
    )


    button_delete = models.TextField(
        max_length=255,
        default='💔 Delete'
    )


    def __str__(self):
        return 'ButtonSummarize'




class ErrorMessages(BaseSingletonMessage):
    # texts for errors and system notices
    failed_downloading = models.TextField(
        max_length=255,
        default='There was some error downloading the file.\nPlease send the voice message again.',
        verbose_name='Message if the file was downloaded unsuccessfully'
    )


    class Meta:
        verbose_name = 'Error Text'
        verbose_name_plural = 'Error Texts'



    def __str__(self):
        return 'Error Texts'





class PrivacyMessages(BaseSingletonMessage):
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



async def get_text(model, key):
    cache_key = (model._meta.label_lower, key)

    if cache_key in cache_messages:
        return cache_messages[cache_key]

    text = await model.get_message_text(key)
    cache_messages[cache_key] = text
    return text