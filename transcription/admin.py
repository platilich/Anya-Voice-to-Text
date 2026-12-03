from django.contrib import admin
from .models import GeminiAPI, SelectedModels
from solo.admin import SingletonModelAdmin


# Register your models here.
admin.site.register(GeminiAPI)



@admin.register(SelectedModels)
class SelectedModels(SingletonModelAdmin):
    change_form_template = "admin/change_form.html"