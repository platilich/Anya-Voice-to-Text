from cachetools import TTLCache
from aiogram.types import FSInputFile


cache_texts = TTLCache(maxsize=1024, ttl=300)
cache_images = TTLCache(maxsize=10, ttl=300)


# Create your models here.
async def get_text_message(model):
    if model in cache_texts:
        return cache_texts[model]

    texts, created = await model.objects.aget_or_create()

    cache_texts[model] = texts

    return cache_texts[model]



async def get_image_message(model):
    data, created = await model.objects.aget_or_create()
    image_name = data.image.name


    if image_name in cache_images:
        return cache_images[model.image.field.name]


    image = FSInputFile(data.image.path)
    cache_images[model.image.field.name] = image


    return image