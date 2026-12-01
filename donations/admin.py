from django.contrib import admin
from solo.admin import SingletonModelAdmin
from .models import DonatePrice, DonationMessages


# Register your models here.
@admin.register(DonatePrice)
class DonationPrice(SingletonModelAdmin):
    pass


@admin.register(DonationMessages)
class DonationMessages(SingletonModelAdmin):
    pass