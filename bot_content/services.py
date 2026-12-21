from cachetools import TTLCache
from aiogram.types import FSInputFile


cache_content = TTLCache(maxsize=1024, ttl=300)
cache_texts = TTLCache(maxsize=10, ttl=300)


# Create your models here.
async def get_content(model):
    if model in cache_content:
        return cache_content[model]

    texts, created = await model.objects.aget_or_create(pk=1)
    image = image_file_ids.get(texts.image.name) or FSInputFile(texts.image.path)

    cache_content[model] = [texts, image]

    return cache_content[model]




image_file_ids: dict[str, str] = {}


def remember_image_file_id(image, sent_message):
    if not sent_message.photo:
        return

    file_id = sent_message.photo[-1].file_id
    image_file_ids[image.name] = file_id

    for content in cache_content.values():
        if content[0].image.name == image.name:
            content[1] = file_id





async def get_title_buttons_for_keyboard(model):
    data, created = await model.objects.aget_or_create()

    return data