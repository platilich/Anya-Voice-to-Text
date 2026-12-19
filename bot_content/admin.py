from django.contrib import admin
from solo.admin import SingletonModelAdmin

from .models import (
    StartContent, ProfileMessages, PrivacyContent,
    ShopTextsInvoice, ShopTextsPurchase, DonationMessages, BroadcastTexts,
    DeleteAccountContent, TranscriptionContent, TextsReferenceLinks, DownloadMediaContent
)

# Register your models here.
models = [StartContent, ProfileMessages, PrivacyContent, ShopTextsInvoice, ShopTextsPurchase, DonationMessages,
          BroadcastTexts, DeleteAccountContent, TranscriptionContent, TextsReferenceLinks, DownloadMediaContent
]


class FixedHeaderSoloModel(SingletonModelAdmin):
    change_form_template = "admin/change_form.html"


for model in models:
    admin.site.register(model, FixedHeaderSoloModel)