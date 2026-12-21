from django.db import models
from solo.models import SingletonModel


# Create your models here.
class DownloadKeyboard(SingletonModel):
    btn_240p = models.CharField(max_length=255, default='240p', verbose_name='Button quality 240p')
    btn_360p = models.CharField(max_length=255, default='360p', verbose_name='Button quality 360p')
    btn_480p = models.CharField(max_length=255, default='480', verbose_name='Button quality 480p')
    btn_720p = models.CharField(max_length=255, default='720', verbose_name='Button quality 720p')
    btn_4k = models.CharField(max_length=255, default='4k', verbose_name='Button quality 4k')
    btn_mp3 = models.CharField(max_length=255, default='mp3', verbose_name='Button mp3')


    class Meta:
        verbose_name = 'Download Keyboard'
        verbose_name_plural = 'Download Keyboard'



    def __str__(self):
        return 'Download keyboard'