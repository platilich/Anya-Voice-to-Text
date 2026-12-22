from django.db import models
from solo.models import SingletonModel


class TranscriptionContent(SingletonModel):
    # --- GEMINI API LIMITS ---
    new_attempt_recognise = models.TextField(
        max_length=500,
        default='🎧 Your voice message is taking a little longer to process. Thanks for your patience 💛',
        verbose_name='Message shown when audio recognition will be retried after Gemini applies a temporary rate limit'
    )


    service_unavailable = models.TextField(
        max_length=255,
        default="😔 <b>Audio processing isn’t available right now.</b><br>Please try again in a little while 💛",
        verbose_name='Message shown when audio processing is temporarily unavailable'
    )


    gemini_limits_ended = models.TextField(
        max_length=500,
        default='🌙 We’ve reached today’s Google AI API limit. Please come back tomorrow 💛',
        verbose_name = 'Message shown to users when the Gemini API limit has been reached'
    )


    # --- USER LIMITS ---
    image = models.ImageField(upload_to='added/', default='default/limits.jpeg', verbose_name='The image appears when user have limits')


    limit_reached_text = models.TextField(
        max_length=255,
        default=(
            "👋 Hey, {name}!\n"
            "⏰ The limits will be updated at 9 UTC\n\n"
            "⭐ Need more right now? Invite a friend who's new to the bot! click the button below and send it to a friend, let him click start.\n\n"
            "✨ You'll get 6 minutes, and he'll get 3 minutes."
        ),
        verbose_name="Daily usage limit reached"
    )


    too_long_text = models.TextField(
        max_length=255,
        default="⌛ Oof, that’s a marathon! 🙈 My servers can’t handle >15 min. Keep it short, please? ✨",
        verbose_name='A message telling you that the voice message is too long'
    )


    # -- FAULTS ---
    failed_downloading = models.TextField(
        max_length=255,
        default='There was some error downloading the file.\nPlease send the voice message again.',
        verbose_name='Message if the file was downloaded unsuccessfully'
    )


    admin_keys = models.TextField(
        max_length=500,
        default=(
            "⚠️ I can’t process requests right now-there may be an issue with the Gemini API keys, or the quota may have run out.\n"
            "👉 <i>Please add or update a key in the admin area, and I’ll be ready to help again 💛</i>"
        ),
        verbose_name='Message shown when Gemini API keys are unavailable'
    )

    about_limits = models.TextField(
        max_length=500,
        default='Without adding a key: you get 3 free minutes every day, and 3 minutes for each invited friend; you can also buy minutes in the store.\n'
                'You can add your Gemini API key to the mini app; we will use it <b>only for you</b>. We will disable all limit restriction - all limits will be applied only to your Gemini key, regardless of the tariff.'
    )


    class Meta:
        verbose_name = "Transcription message Setting"
        verbose_name_plural = "Transcription message Settings"



    def __str__(self):
        return 'Transcription message Settings'