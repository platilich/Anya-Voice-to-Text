from django.contrib import admin
from .models import ProfileMessages
from solo.admin import SingletonModelAdmin




@admin.register(ProfileMessages)
class ProfileMessages(SingletonModelAdmin):
    pass