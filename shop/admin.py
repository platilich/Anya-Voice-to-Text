from django.contrib import admin
from solo.admin import SingletonModelAdmin
from .models import ShopMinutePrice, ShopStatus


# Register your models here.
for model in [ShopStatus, ShopMinutePrice]:
    @admin.register(model)
    class Singleton(SingletonModelAdmin):
        pass