from django.contrib import admin
from solo.admin import SingletonModelAdmin
from .models import DonatePrice, DonationTransactions


# Register your models here.
@admin.register(DonatePrice)
class DonationPrice(SingletonModelAdmin):
    change_form_template = "admin/change_form.html"



admin.site.register(DonationTransactions)