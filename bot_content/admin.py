from django.contrib import admin
from .models import (
    StartContent, ProfileMessages, PrivacyContent,
    ShopTexts, DonationMessages, BroadcastTexts,
    DeleteAccountContent, TranscriptionContent, TextsReferenceLinks
)
from solo.admin import SingletonModelAdmin


# Register your models here.
models = [StartContent, ProfileMessages, PrivacyContent, ShopTexts, DonationMessages,
          BroadcastTexts, DeleteAccountContent, TranscriptionContent, TextsReferenceLinks
]



for model in models:
    admin.site.register(model, SingletonModelAdmin)
