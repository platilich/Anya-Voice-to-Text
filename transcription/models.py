from django.db import models
from cachetools import TTLCache
from solo.models import SingletonModel


selected_models = TTLCache(maxsize=2, ttl=180)
cache_text_transcription = TTLCache(maxsize=3, ttl=180)



# Create your models here.
class SelectedModels(SingletonModel):
    voice_processing_model = models.CharField(max_length=50, default='gemini-3.5-transcribe', verbose_name='Current model for audio transcription')
    text_processing_model = models.CharField(max_length=50, default= 'gemini-3.1-flash-lite', verbose_name='Current model for shortening text')



    def __str__(self):
        return 'Selected models'


    class Meta:
        verbose_name = 'Selected Model'
        verbose_name_plural = 'Selected Model'




async def get_selected_models(type_model: str):
    data = await SelectedModels.aget_solo()

    if type_model == 'voice':
        return data.voice_processing_model


    if type_model == 'text':
        return data.text_processing_model


    return data




class GeminiAPI(models.Model):
    name = models.CharField(max_length=30, verbose_name='Key name')
    api_key = models.CharField(max_length=255, verbose_name='Insert a spare API key (from aistudio.google.com)')
    added_at = models.DateTimeField(auto_now_add=True)




    def __str__(self):
        return self.name


    class Meta:
        verbose_name = 'Gemini API Keys'
        verbose_name_plural = 'Gemini API Keys'




async def get_api_keys():
    keys = []


    async for key in GeminiAPI.objects.all():
        keys.append(key.api_key)


    # --- returning the keys in the dictionary ---
    return keys




async def no_api_keys():
    keys = []


    async for key in GeminiAPI.objects.all():
        keys.append(key.api_key)


    if len(keys) == 0:
        return True


    return False