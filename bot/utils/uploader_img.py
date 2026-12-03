from aiogram.types import FSInputFile
from django.db.models.fields.files import ImageFieldFile



async def get_image(image: ImageFieldFile) -> FSInputFile:
    return FSInputFile(image.path)