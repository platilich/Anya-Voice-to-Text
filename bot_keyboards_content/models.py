from django.db import models
from solo.models import SingletonModel



# Create your models here.
class HomeKeyboard(SingletonModel):
    btn_profile = models.CharField(max_length=255, default='Profile', verbose_name='Button profile')
    btn_usage = models.CharField(max_length=255, default='Usage', verbose_name='Button usage')
    btn_shop = models.CharField(max_length=255, default='Shop', verbose_name='Button shop')
    btn_about = models.CharField(max_length=255, default='How it works', verbose_name='Button about')


    class Meta:
        verbose_name = 'Home keyboard'
        verbose_name_plural = 'Home keyboard'



    def __str__(self):
        return 'Manage Home Keyboard'



class ProfileKeyboard(SingletonModel):
    btn_copy_ref_link = models.CharField(max_length=255, default='Copy', verbose_name='Button copy the ref link')
    btn_add_key = models.CharField(max_length=255, default='Add', verbose_name='Button add')
    btn_delete_key = models.CharField(max_length=255, default='Delete', verbose_name='Button delete')
    btn_back = models.CharField(max_length=255, default='Back', verbose_name='Button back')


    class Meta:
        verbose_name = 'Profile keyboard'
        verbose_name_plural = 'Profile keyboard'



    def __str__(self):
        return 'Manage Profile Keyboard'



class DeletingAccountKeyboard(SingletonModel):
    btn_delete = models.CharField(max_length=255, default='Sure, delete my account', verbose_name='Button delete account')
    btn_cancel = models.CharField(max_length=255, default='Well, no', verbose_name='Button cancel delete account')



    class Meta:
        verbose_name = 'Delete Account Keyboard'
        verbose_name_plural = 'Delete Account Keyboard'


    def __str__(self):
        return 'Manage delete account keyboard'



class ShopKeyboard(SingletonModel):
    btn_buy = models.CharField(max_length=255, default='Pay', verbose_name='Button pay')
    btn_terms = models.CharField(max_length=255, default='Terms', verbose_name='Button terms')
    btn_back = models.CharField(max_length=255, default='Back', verbose_name='Button back')



    class Meta:
        verbose_name = 'Manage Shop Keyboard'
        verbose_name_plural = 'Manage Shop Keyboard'


    def __str__(self):
        return 'Manage shop keyboard'



class UsageKeyboard(SingletonModel):
    btn_back = models.CharField(max_length=255, default='Back', verbose_name='Button back')


    class Meta:
        verbose_name = 'Manage Usage Keyboard'
        verbose_name_plural = 'Manage Usage Keyboard'



    def __str__(self):
        return 'Manage Usage Keyboard'