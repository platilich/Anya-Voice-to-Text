from aiogram.types import FSInputFile, Message
from django.db.models.fields.files import ImageFieldFile


image_id: dict[str, str] = {}


async def get_image(image: ImageFieldFile) -> FSInputFile | str:
    if image.name in image_id:
        return image_id[image.name]

    return FSInputFile(image.path)



async def cache_image_id(image: ImageFieldFile, sent_message: Message):
    if sent_message.photo:
        image_id[image] = sent_message.photo[-1].file_id