from solo.models import SingletonModel
from django.db import models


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


    lang_changed = models.TextField(
        default='Language successfully changed',
        verbose_name='Notification that the language has been successfully changed'
    )



    def __str__(self):
        return 'Handler /start message settings'



    class Meta:
        verbose_name = 'Handler /start message settings'
        verbose_name_plural = 'Handler /start message settings'