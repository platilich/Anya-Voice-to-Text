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



# --- other for user profile header and stats ---
class ProfileContent(SingletonModel):
    image = models.ImageField(upload_to='added/', default='default/profile.jpeg', verbose_name='The image appears when using the /profile command')


    text = models.TextField(
        max_length=100,
        default='Your data\n'
                '<b>ID</b>: <code>{user_id}</code>\n'
                '<b>Name</b>: <code>{name}</code>\n'
                '<b>Nickname</b>: <code>{nickname}</code>\n'
                '<b>Created at</b>: <code>{created_at}</code>\n\n\n'
                '<b>You can invite a friend by using the button to copy your personal link below.</b>'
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



class CallbackManageKey(SingletonModel):
    image = models.ImageField(
        upload_to='added/',
        default='default/add_key.jpeg'
    )


    add_key = models.TextField(
        default='Send the API key via message or click the button below.',
        verbose_name='Manage key'
    )


    key_added = models.TextField(
        default='The key has been added.',
        verbose_name='A message indicating that the key has been successfully added.'
    )

    key_deleted = models.TextField(
        default='The key has been deleted.',
        verbose_name='A message indicating that the key has been successfully removed.'
    )



    add_key_btn = models.CharField(default='Add API key', verbose_name='The button to add the API key')
    delete_key_btn = models.CharField(default='Delete API key', verbose_name='The button to delete the API key')


    class Meta:
        verbose_name = 'Manage key'
        verbose_name_plural = 'Manage key'


    def __str__(self):
        return 'Manage key'




class CallbackManageAccount(SingletonModel):
    image = models.ImageField(
        upload_to='added/',
        default='default/delete_account.jpeg'
    )


    deleting_account = models.CharField(
        default='Account deletion.\nWe will immediately delete everything about you, including API keys.',
        verbose_name='Account deletion message'
    )


    account_deleted = models.TextField(
        default='The account has been deleted.',
        verbose_name='A message indicating that the account has been successfully deleted.'
    )


    deleting_account_sure = models.CharField(
        default='I’m sure, delete it.',
        verbose_name='The button confirming account deletion'
    )


    cancel_deleting_account = models.CharField(
        default='Well, no',
        verbose_name='The button that cancels the deletion'
    )


    class Meta:
        verbose_name = 'Manage key'
        verbose_name_plural = 'Manage key'



    def __str__(self):
        return 'Manage key'





# --- other for invoicing and successful payments ---
class ShopContentInvoice(SingletonModel):
    image = models.ImageField(upload_to='added/', default='default/package_three_minutes.jpeg', verbose_name='Image displayed in the command /shop')

    invoice_title = models.TextField(
        max_length=255,
        default="Buy minute package",
        verbose_name="Invoice Title"
    )


    invoice_description = models.TextField(
        default="Buy a minute package in Ani, 3 minutes, for 7 days",
        verbose_name="Invoice Description"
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
        return 'Shop other invoice'


    class Meta:
        verbose_name = 'Shop other invoice'
        verbose_name_plural = 'Shop other invoice'




class ShopContentPurchase(SingletonModel):
    image_success_purchase = models.ImageField(upload_to='added/', default='default/success_donate.jpg', verbose_name='Image displayed when success purchase')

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

    refund_payment = models.TextField(
        max_length=255,
        default='✅ All sorted!\nI’ve sent the money back to your account.',
        verbose_name='Refund confirmation'

    )


    def __str__(self):
        return 'Shop other purchase'


    class Meta:
        verbose_name = 'Shop other purchase'
        verbose_name_plural = 'Shop other purchase'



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




class CallbackUsage(SingletonModel):
    image = models.ImageField(upload_to='added/', default='default/usage.jpeg', verbose_name='Image for callback usage')

    balance = models.TextField(max_length=500, default='Your seconds balance: {seconds_balance}', verbose_name='Displaying balance')

    count_processed = models.TextField(max_length=500,
        default='Total voice message processed: {count_processed}', verbose_name='Displaying total voice message')


    about = models.TextField(
        max_length=1000,
        default='There are 3 minutes per day per person without a personal API key\n'
                'you can also invite friends and get additional minutes.\n\n'
                'Add your Gemini API key to your profile - then the bot’s limits won’t restrict you.\n'
                'Only the Gemini API’s own limits for your account will remain.',
        verbose_name='About how limits work.'
    )





async def get_content(model):
    if model in cache_content:
        return cache_content[model]

    texts, created = await model.objects.aget_or_create(pk=1)
    image = image_file_ids.get(texts.image.name) or FSInputFile(texts.image.path)

    cache_content[model] = [texts, image]

    return cache_content[model]




image_file_ids: dict[str, str] = {}


def remember_image_file_id(image, sent_message):
    if not sent_message.photo:
        return

    file_id = sent_message.photo[-1].file_id
    image_file_ids[image.name] = file_id

    for content in cache_content.values():
        if content[0].image.name == image.name:
            content[1] = file_id





async def get_title_buttons_for_keyboard(model):
    data, created = await model.objects.aget_or_create()

    return data