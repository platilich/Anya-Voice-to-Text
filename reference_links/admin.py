from django.contrib import admin
from solo.admin import SingletonModelAdmin
from .models import StartMessageSettings, CountMinutes, TextsReferenceLinks, InvitedBy



# Register your models here.
models = [StartMessageSettings, CountMinutes, TextsReferenceLinks]



for i in models:
    @admin.register(i)
    class i(SingletonModelAdmin):
        pass




admin.site.register(InvitedBy)