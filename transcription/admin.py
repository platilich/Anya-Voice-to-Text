from django.contrib import admin
from .models import MainGeminiKey, SelectedModels, UsersKeys
from solo.admin import SingletonModelAdmin


# Register your models here.
class SingletonSimple(SingletonModelAdmin):
    change_form_template = "admin/change_form.html"



@admin.register(SelectedModels)
class SelectedModels(SingletonSimple):
    pass



@admin.register(MainGeminiKey)
class MainGeminiKey(SingletonSimple):
    pass


admin.site.register(UsersKeys)