from bot.services.system_prompt import SYSTEM_PROMPT_MAKE_PDF
from transcription.models import get_api_key, get_selected_models

from google import genai
from google.genai import types


async def make_text_in_html(user_id, text: str):
    key = await get_api_key()
    selected_model = await get_selected_models('text')


    client = genai.Client(api_key=key)

    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=text),
            ],
        ),
    ]

    generate_content_config = types.GenerateContentConfig(
        system_instruction=[
            types.Part.from_text(text=SYSTEM_PROMPT_MAKE_PDF)
        ],
    )


    response = await client.aio.models.generate_content(
        model=selected_model,
        contents=contents,
        config=generate_content_config,
    )


    result = str(response.text)

    with open(f'{user_id}.html', 'w+') as file:
        file.write(result)

    return f'{user_id}.html'
