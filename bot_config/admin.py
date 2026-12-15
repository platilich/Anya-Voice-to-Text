from django.contrib import admin
from solo.admin import SingletonModelAdmin
from .models import Protection



# Register your models here.
@admin.register(Protection)
class Protection(SingletonModelAdmin):
    change_form_template = "admin/change_form.html"