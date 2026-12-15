from django.db import models
from solo.models import SingletonModel
from cachetools import TTLCache
from aiogram.types import FSInputFile
from math import inf



cache_content = TTLCache(maxsize=inf, ttl=300)
cache_texts = TTLCache(maxsize=10, ttl=300)


# Create your models here.
class StartContent(SingletonModel):
    image = models.ImageField(upload_to='added/', default='default/instruction.jpeg', verbose_name='The image appears when using the /start command')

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

        verbose_name='Start message for new invited user'
    )



    def __str__(self):
        return 'Handler /start message settings'



    class Meta:
        verbose_name = 'Handler /start message settings'
        verbose_name_plural = 'Handler /start message settings'



# --- texts for user profile header and stats ---
class ProfileMessages(SingletonModel):
    image = models.ImageField(upload_to='added/', default='default/profile.jpeg', verbose_name='The image appears when using the /profile command')

    header = models.TextField(
        max_length=255,
        default="👋 Hey <b>{name}</b>! Here’s everything I know about your stats so far 🎯\n",
        verbose_name='Header ({name})'
    )

    statistic = models.TextField(
        max_length=255,
        default="🎙️ Total items I’ve recognized for you: <b>{recognised}</b> ✨",
        verbose_name='Recognized items count'
    )


    left_usage_transcription = models.TextField(
        max_length=255,
        default='🕓 Balance: {left_seconds} seconds for voice messages/video notes',
        verbose_name='Balance left (seconds)'
    )


    left_usage_downloading = models.TextField(
        max_length=255,
        default='🕓 Balance: {left_minutes} seconds',
        verbose_name='Balance left (seconds)'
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


    button_copy_title = models.TextField(
        max_length=255,
        default='❤️ Copy',
        verbose_name='The name of copy button in the profile'
    )



    def __str__(self):
        return 'Profile Texts'


    class Meta:
        verbose_name = 'Profile Message'
        verbose_name_plural = 'Profile Messages'



class PrivacyContent(SingletonModel):
    image = models.ImageField(upload_to='added/', default='default/privacy.jpeg', verbose_name='The image appears when using the /privacy command')

    about_privacy = models.TextField(
        default=(
            "<b>Privacy</b>\n"
            "Voice and video messages are processed for speech recognition.\n"
            "Audio data is sent to the Gemini API for processing.\n\n"
            "<b>Data we store:</b> user ID, name, username, recognition count, "
            "seconds balance, number of invited users, account creation date, "
            "and ban status.\n\n"
            "Voice and video messages are not stored on our server; they are "
            "deleted after processing.\n\n"
            "Google’s processing of data is governed by Google’s Privacy Policy."
        ),
        verbose_name="Privacy message",
        help_text="Telegram HTML formatting is supported, for example <b>text</b>.",
    )


    class Meta:
        verbose_name = 'Privacy command content'
        verbose_name_plural = 'Privacy command content'



    def __str__(self):
        return 'Privacy command content'


# --- texts for invoicing and successful payments ---
class ShopTexts(SingletonModel):
    image_invoice = models.ImageField(upload_to='added/', default='default/package_three_minutes.jpeg', verbose_name='Image displayed in the command /shop')

    invoice_title = models.TextField(
        max_length=255,
        default="Buy minute package",
        verbose_name="Invoice Title"
    )


    invoice_description = models.TextField(
        default="Buy a minute package in Ani, 3 minutes, for 7 days",
        verbose_name="Invoice Description"
    )


    success_bought = models.TextField(
        max_length=255,
        default="✨ {name}, thank you very much for your purchase! ❤️",
        verbose_name="Success purchase message"
    )


    failed_payment = models.TextField(
        max_length=255,
        default=(
            "⚠️ Looks like the price changed, or the payment was made in a different currency. "
            "I’ll send the money back to your account.\n\n"
            "Please get a new invoice with /shop."
        ),
        verbose_name='Price change or currency mismatch notice',

    )


    image_success_purchase = models.ImageField(upload_to='added/', default='default/success_donate.jpg', verbose_name='Image displayed when success purchase')


    refund_payment = models.TextField(
        max_length=255,
        default='✅ All sorted!\nI’ve sent the money back to your account.',
        verbose_name='Refund confirmation'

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




    def __str__(self):
        return 'Shop texts'



    class Meta:
        verbose_name = 'Shop texts'
        verbose_name_plural = 'Shop texts'



# --- texts for invoicing and successful payments ---
class DonationMessages(SingletonModel):
    image_invoice = models.ImageField(upload_to='added/', default='default/donate.jpeg', verbose_name='Image displayed in the invoice payment')

    invoice_title = models.TextField(
        max_length=255,
        default="Support the project with Anya",
        verbose_name="Invoice Title"
    )

    invoice_description = models.TextField(
        default="A small donation to support the project — 1 star.",
        verbose_name="Invoice Description"
    )


    image_success = models.ImageField(upload_to='added/', default='default/success_donate.jpg', verbose_name="Success donation image")


    success_donate = models.TextField(
        max_length=255,
        default=(
            "✨ {name}, thanks so much for the donation! ❤️"
        ),
        verbose_name="Success Purchase Message ({name}, {payment_info.total_amount})"
    )


    button_gift_one_star = models.TextField(
        max_length=255,
        default="❤️ Gift 1 ⭐",
        verbose_name='Gift btn'
    )



    def __str__(self):
        return 'Donation texts'



    class Meta:
        verbose_name = 'Donation text'
        verbose_name_plural = 'Donation texts'





class BroadcastTexts(SingletonModel):
    broadcast_image = models.ImageField(upload_to='added/', default='default/broadcast.jpeg', verbose_name='Image displayed in the morning broadcast')

    text = models.TextField(
        default='Hi, I added 3 minutes to you, have a nice day!',
        verbose_name='Daily bonus message'

    )

    class Meta:
        verbose_name = 'Morning broadcast text message'
        verbose_name_plural = 'Morning broadcast text message'


    def __str__(self):
        return 'Morning broadcast text message'





class DeleteAccountContent(SingletonModel):
    confirmation_text = models.TextField(
        default="💔 Are you sure? Do you want to <b>delete your account</b>?",
        verbose_name="Account deletion confirmation",
    )

    deleted_text = models.TextField(
        default=(
            "{name}, bye! Thanks for being with me...\n"
            "<b>All data about you has been deleted.</b>\n"
            "If you change your mind, come back!"
        ),
        verbose_name="Account deletion confirmation message",
        help_text="Available placeholder: {name}",
    )


    cancel_button_text = models.CharField(
        max_length=100,
        default="✅ Cancel",
        verbose_name="Cancel button text",
    )


    delete_button_text = models.CharField(
        max_length=100,
        default="💔 Delete",
        verbose_name="Delete button text",
    )


    class Meta:
        verbose_name = "Account deletion content"
        verbose_name_plural = "Account deletion content"


    def __str__(self):
        return "Account deletion content"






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
    limit_reached_image = models.ImageField(upload_to='added/', default='default/limits.jpeg', verbose_name='The image appears when user have limits')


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


    summarize_button_text = models.CharField(
        max_length=100,
        default="✨ Summarize",
        verbose_name="Summarize button text",
    )


    summarize_button_is_active = models.BooleanField(default=True, verbose_name='Show summarize button')



    class Meta:
        verbose_name = "Transcription message Setting"
        verbose_name_plural = "Transcription message Settings"



    def __str__(self):
        return 'Transcription message Settings'




class TextsReferenceLinks(SingletonModel):
    # --- for new user ---
    ref_link_success_new_user = models.TextField(
        max_length=255,
        default='✨ Enjoy 3 free minutes-you’re here thanks to a friend! ✨',
        verbose_name='Message for the invited new user'

    )

    # --- for owner link ---
    ref_link_success_new_user_image = models.ImageField(upload_to='added/', default='default/free_minutes.jpeg', verbose_name='Image for the invited new user')


    ref_link_success_owner = models.TextField(
        max_length=255,
        default='✨ Your friend, {name}, followed the link! You both get 3 minutes! ✨',
        verbose_name='Message for the inviter'

    )


    class Meta:
        verbose_name = 'Setting reference links'
        verbose_name_plural = 'Setting reference links'


    def __str__(self):
        return 'Setting reference links'




class DownloadMediaContent(SingletonModel):
    invalid_link = models.TextField(
        max_length=255,
        default='Send a url in format: ',
        verbose_name='Error message for an invalid link'
    )

    downloading_content_text = models.TextField(
        max_length=255,
        default='<b>⬇ Downloading</b>',
        verbose_name='The message after selecting the quality, when downloading'
    )

    downloaded_content_text = models.TextField(
        max_length=255,
        default='❤️ <b>Quality {height}p</b>',
        verbose_name='The caption to the downloaded video indicating the quality'
    )

    error_text = models.TextField(
        max_length=255,
        default='❌ Something went wrong',
        verbose_name='If something went wrong: the broadcast, etc. cannot be downloaded'
    )


    quality_is_not_available = models.TextField(
        max_length=255,
        default='❌ This video is not available in (height) quality.',
        verbose_name='A message if this quality is not available'
    )


    class Meta:
        verbose_name = 'Download media content'
        verbose_name_plural = 'Download media content'


    def __str__(self):
        return 'Download media content'






async def get_content(model):
    if model in cache_content:
        return cache_content[model]

    texts, created = await model.objects.aget_or_create(pk=1)
    image = FSInputFile(texts.image.path)

    cache_content[model] = [texts, image]

    return cache_content[model]



async def get_texts(model):
    if model in cache_texts:
        return cache_texts[model]

    texts, created = await model.objects.aget_or_create(pk=1)

    cache_texts[texts] = texts

    return texts




async def get_image(model):
    if model in cache_texts:
        texts = cache_texts[model]

        image = texts.image.path
        image = FSInputFile(image)

        return image


    texts = await get_texts(model)


    image = texts.image.path
    image = FSInputFile(image)


    return image