from django.contrib import admin
from solo.admin import SingletonModelAdmin


from bot_content.models.download import DownloadMediaContent
from bot_content.models.keyboards import DownloadKeyboard
from bot_content.models.reference import TextsReferenceLinks
from bot_content.models.start import StartContent
from bot_content.models.transcription import TranscriptionContent



# Register your models here.
models = [DownloadMediaContent, StartContent, DownloadKeyboard, TextsReferenceLinks, TranscriptionContent
]


class FixedHeaderSoloModel(SingletonModelAdmin):
    change_form_template = "admin/change_form.html"


for model in models:
    admin.site.register(model, FixedHeaderSoloModel)