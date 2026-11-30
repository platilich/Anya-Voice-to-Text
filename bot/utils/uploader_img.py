from pathlib import Path
from aiogram.types import FSInputFile


async def get_image(image_name):
    project_root = Path(__file__).resolve().parent.parent
    screen_file = project_root / "screens" / image_name
    photo = FSInputFile(screen_file)

    return photo