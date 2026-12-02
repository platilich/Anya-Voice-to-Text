from django.contrib import admin
from solo.admin import SingletonModelAdmin
from .models import Protection



# Register your models here.
admin.register(Protection)
class Protection(SingletonModelAdmin):
    pass