from django.db import models
from solo.models import SingletonModel


class DownloadMediaContent(SingletonModel):
    invalid_link = models.TextField(
        max_length=255,
        default='Send a url in format: ',
        verbose_name='Error message for an invalid link'
    )

    downloading_content_text = models.TextField(
        max_length=255,
        default='<b>⬇ Downloading</b>',
        verbose_name='The message after selecting the quality, when downloading'
    )

    downloaded_content_text = models.TextField(
        max_length=255,
        default='❤️ <b>Quality {height}p</b>',
        verbose_name='The caption to the downloaded video indicating the quality'
    )

    error_text = models.TextField(
        max_length=255,
        default='❌ Something went wrong',
        verbose_name='If something went wrong: the broadcast, etc. cannot be downloaded'
    )


    quality_is_not_available = models.TextField(
        max_length=255,
        default='❌ This video is not available in (height) quality.',
        verbose_name='A message if this quality is not available'
    )


    class Meta:
        verbose_name = 'Download media content'
        verbose_name_plural = 'Download media content'


    def __str__(self):
        return 'Download media content'