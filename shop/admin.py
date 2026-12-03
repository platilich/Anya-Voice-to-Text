from django.contrib import admin
from solo.admin import SingletonModelAdmin
from .models import ShopMinutePrice, ShopStatus, Payments


class FixedHeaderSoloModel(SingletonModelAdmin):
    change_form_template = "admin/change_form.html"


# Register your models here.
for model in [ShopStatus, ShopMinutePrice]:
    admin.site.register(model, FixedHeaderSoloModel)



admin.site.register(Payments)