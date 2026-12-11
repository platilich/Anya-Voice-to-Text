from transcription.models import get_api_key, get_selected_models, user_have_keys, get_user_keys
from google import genai
from bot.logger import logger
from google.genai import errors



async def send_recognize(key: str, path: str, selected_model: str):
    client = genai.Client(
        api_key=key,
        http_options={"api_version": "v1beta"}
    )

    audio_file = client.files.upload(file=path)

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

    return [0, response]




async def recognize(user_id, path: str) :
    # --- getting api keys, if the user has keys, we use their keys; if not, we use our main key ---
    if await user_have_keys(user_id):
        keys = await get_user_keys(user_id)
        logger.info('The user has the keys, we’ll use them.')

    else:
        keys = await get_api_key()
        logger.info('The user doesn’t have their own keys; we’re using our own keys.')


    selected_model = await get_selected_models('voice')

    last_error_code = None


    if len(keys) == 0:
        logger.info('возраещаем везде None')
        return [404, None]



    for key in keys:
        try:
            response = await send_recognize(key, path, selected_model)
            return response


        except errors.APIError as e:
            logger.error(f"error: {e}")
            last_error_code = e.code
            continue



        except Exception as e:
            logger.error(f'error: {e}')
            continue


    return [last_error_code, None]