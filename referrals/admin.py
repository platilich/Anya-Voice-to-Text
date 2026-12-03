from django.contrib import admin
from .models import ReferralInvite, ReferralRewardSettings
from solo.admin import SingletonModelAdmin


# Register your models here.
admin.site.register(ReferralInvite)


@admin.register(ReferralRewardSettings)
class ReferralRewardSettings(SingletonModelAdmin):
    change_form_template = "admin/change_form.html"