from django.db import models
from solo.models import SingletonModel


class TextsReferenceLinks(SingletonModel):
    # --- for new user ---
    ref_link_success_new_user = models.TextField(
        max_length=255,
        default='✨ Enjoy 3 free minutes-you’re here thanks to a friend! ✨',
        verbose_name='Message for the invited new user'

    )

    # --- for owner link ---
    ref_link_success_new_user_image = models.ImageField(upload_to='added/', default='default/free_minutes.jpeg', verbose_name='Image for the invited new user')


    ref_link_success_owner = models.TextField(
        max_length=255,
        default='✨ Your friend, {name}, followed the link! You both get 3 minutes! ✨',
        verbose_name='Message for the inviter'

    )


    class Meta:
        verbose_name = 'Setting reference links'
        verbose_name_plural = 'Setting reference links'


    def __str__(self):
        return 'Setting reference links'