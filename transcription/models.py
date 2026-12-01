from django.db import models
from cachetools import TTLCache
from solo.models import SingletonModel


selected_models = TTLCache(maxsize=2, ttl=180)
cache_text_transcription = TTLCache(maxsize=3, ttl=180)



# Create your models here.
class Button(SingletonModel):
    button_summarize_title = models.TextField(
        max_length=255,
        default='✨ Summarize',
        verbose_name='The name of the summary button (shorten the text, for voice messages where there are > 50 words)'
    )


    class Meta:
        verbose_name = 'Button Summarize'
        verbose_name_plural = 'Button Summarize'

    def __str__(self):
        return 'Button Summarize'



class TranscriptionMessageSettings(SingletonModel):
    new_attempt_recognise = models.TextField(
        max_length=500,
        default='🎧 Your voice message is taking a little longer to process. Thanks for your patience 💛',
        verbose_name='Message shown when audio recognition will be retried after Gemini applies a temporary rate limit'
    )


    gemini_limits_ended = models.TextField(
        max_length=500,
        default='🌙 We’ve reached today’s Google AI API limit. Please come back tomorrow 💛',
        verbose_name = 'Message shown to users when the Gemini API limit has been reached'
    )


    gemini_limits_ended_for_admin = models.TextField(
        max_length=500,
        default='⚠️ We’ve reached the Gemini AI API limit for now. Please try again a little later 💛',
        verbose_name = 'Message shown to the admin when the Gemini API limit has been reached'

    )


    service_unavailable = models.TextField(
        max_length=255,
        default="😔 <b>Audio processing isn’t available right now.</b><br>Please try again in a little while 💛",
        verbose_name='Message shown when audio processing is temporarily unavailable'
    )

    service_unavailable_or_limits = models.TextField(
        max_length=255,
        default='<p>🌧️ Sorry, I can’t process your message right now.</p><p>Something went wrong, or we’ve reached the Gemini API limit. Please try again soon 💛</p>',
        verbose_name='Message shown when an unexpected error occurs and its cause is unknown'
    )


    admin_no_keys = models.TextField(
        max_length=500,
        default=(
            "⚠️ I can’t process requests right now—there may be an issue with the Gemini API keys, or the quota may have run out.\n"
            "👉 <i>Please add or update a key in the admin area, and I’ll be ready to help again 💛</i>"
        ),
        verbose_name='Message shown when Gemini API keys are unavailable'
    )

    # ERROR
    failed_downloading = models.TextField(
        max_length=255,
        default='There was some error downloading the file.\nPlease send the voice message again.',
        verbose_name='Message if the file was downloaded unsuccessfully'
    )



    class Meta:
        verbose_name = "Transcription Message Setting"
        verbose_name_plural = "Transcription Message Settings"



    def __str__(self):
        return 'Transcription Message Settings'


async def get_error_texts_during_transcription(key: str):
    # --- if the value is in the cache, we return it ---
    if key in cache_text_transcription:
        return cache_text_transcription[key]

    # --- getting a new value from the database ---
    result, created = await TranscriptionMessageSettings.objects.aget_or_create()

    # --- cached to reduce database load ---
    cache_text_transcription[key] = getattr(result, key)

    return cache_text_transcription[key]


class LimitMessages(SingletonModel):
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





class SelectedModels(SingletonModel):
    voice_processing_model = models.CharField(max_length=50, default='gemini-3.5-transcribe', verbose_name='Current model for audio transcription')
    text_processing_model = models.CharField(max_length=50, default= 'gemini-3.1-flash-lite', verbose_name='Current model for shortening text')



    def __str__(self):
        return 'Selected models'


    class Meta:
        verbose_name = 'Selected Model'
        verbose_name_plural = 'Selected Model'




async def get_selected_models(type_model: str):
    data = await SelectedModels.aget_solo()

    if type_model == 'voice':
        return data.voice_processing_model


    if type_model == 'text':
        return data.text_processing_model


    return data




class GeminiAPI(models.Model):
    name = models.CharField(max_length=30, verbose_name='Key name')
    api_key = models.CharField(max_length=255, verbose_name='Insert a spare API key (from aistudio.google.com)')
    added_at = models.DateTimeField(auto_now_add=True)




    def __str__(self):
        return self.name


    class Meta:
        verbose_name_plural = 'Gemini API Keys'




async def get_api_keys():
    keys = []


    async for key in GeminiAPI.objects.all():
        keys.append(key.api_key)


    # --- returning the keys in the dictionary ---
    return keys



async def no_api_keys():
    keys = []


    async for key in GeminiAPI.objects.all():
        keys.append(key.api_key)


    if len(keys) == 0:
        return True


    return False