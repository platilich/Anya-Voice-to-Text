from transcription.models import get_api_keys, get_selected_models
from google import genai
from bot.logger import logger
from google.genai import errors
import asyncio




async def recognize(path: str) :
    keys = await get_api_keys()
    selected_model = await get_selected_models('voice')

    last_error_code = None

    if keys is None:
        logger.info('возраещаем везде None')
        return [404, None]



    for key in keys:
        try:
            client = genai.Client(
                api_key=key,
                http_options={"api_version": "v1beta"}
            )

            # 1. Загружаем файл через Files API
            audio_file = asyncio.run(client.aio.files.upload(file=path))

            # 2. Вызываем interactions.create с правильной структурой словаря для файла
            response = client.interactions.create(
                model=selected_model,
                input=[
                    {
                        "type": "audio",
                        "uri": audio_file.uri,
                        "mime_type": audio_file.mime_type,
                    }
                ],
            )

            try:
                client.files.delete(name=str(audio_file.name))

            except Exception as e:
                logger.info(f"couldn't delete file from google server: {e}")



            response = str(response.output_text)

            last_error_code = 0
            return [0, response]


        except errors.APIError as e:
            logger.error(f"error: {e}")
            last_error_code = e.code
            continue



        except Exception as e:
            logger.error(f'error: {e}')
            continue


    return [last_error_code, None]