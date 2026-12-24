from solo.admin import SingletonModelAdmin
from django.contrib import admin

from bot_content.models.download import DownloadMediaContent
from bot_content.models.keyboards import DownloadKeyboard
from bot_content.models.reference import TextsReferenceLinks
from bot_content.models.start import StartContent
from bot_content.models.transcription import TranscriptionContent

from modeltranslation.translator import register, TranslationOptions
from modeltranslation.admin import TranslationAdmin


# Register your models here.
class NativeSingleModel(TranslationAdmin, SingletonModelAdmin):
    change_form_template = "admin/change_form.html"


@register(StartContent)
class StartContentTranslationOption(TranslationOptions):
    fields = ('start_text', 'start_text_invited_user', 'lang_changed')


@register(DownloadMediaContent)
class DownloadMediaContentTranslationOption(TranslationOptions):
    fields = ('invalid_link', 'downloading_content_text', 'downloaded_content_text', 'error_text', 'quality_is_not_available')



@register(DownloadKeyboard)
class DownloadKeyboardTranslationOption(TranslationOptions):
    fields = ('btn_240p', 'btn_360p', 'btn_480p', 'btn_720p', 'btn_4k', 'btn_mp3')


@register(TextsReferenceLinks)
class TextReferenceLinksTranslationOption(TranslationOptions):
    fields = ('ref_link_success_new_user', 'ref_link_success_owner')


@register(TranscriptionContent)
class TranscriptionContentTranslationOption(TranslationOptions):
    fields = ('new_attempt_recognise', 'service_unavailable',
              'gemini_limits_ended', 'limit_reached_text',
              'too_long_text', 'failed_downloading', 'failed_downloading', 'admin_keys', 'about_limits')



@admin.register(StartContent)
class StartContentAdminContent(NativeSingleModel):
    pass

@admin.register(DownloadMediaContent)
class DownloadMediaContentAdmin(NativeSingleModel):
    pass


@admin.register(DownloadKeyboard)
class DownloadKeyboardContentAdmin(NativeSingleModel):
    pass


@admin.register(TextsReferenceLinks)
class TextsReferenceLinksContentAdmin(NativeSingleModel):
    pass


@admin.register(TranscriptionContent)
class TranscriptionContentContentAdmin(NativeSingleModel):
    pass