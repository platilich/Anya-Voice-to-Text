from django.contrib import admin
from solo.admin import SingletonModelAdmin

from .models import (
    StartContent, ProfileContent,
    CallbackManageAccount, ShopContentPurchase, BroadcastTexts,
    ShopContentInvoice, TranscriptionContent, TextsReferenceLinks, DownloadMediaContent
)

# Register your models here.
models = [StartContent, ProfileContent, ShopContentPurchase, ShopContentInvoice, CallbackManageAccount,
          BroadcastTexts, TranscriptionContent, TextsReferenceLinks, DownloadMediaContent
]


class FixedHeaderSoloModel(SingletonModelAdmin):
    change_form_template = "admin/change_form.html"


for model in models:
    admin.site.register(model, FixedHeaderSoloModel)