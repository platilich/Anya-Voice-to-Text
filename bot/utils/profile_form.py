import html

from bot_content.models import (
    ProfileMessages,
    get_texts,
)

from users.models import get_statistic, get_usage_for_profile, get_balance_download_for_profile




async def profile_message(user_id: int, name: str):
    # --- getting data from bd ---
    all_time_recognised = await get_statistic(user_id=user_id)
    left_minutes_for_transcription = await get_usage_for_profile(user_id=user_id)
    left_minutes_for_download = await get_balance_download_for_profile(user_id)


    v_minutes, v_seconds = divmod(max(0, int(left_minutes_for_transcription)), 60)
    # d_minutes, d_seconds = divmod(max(0, int(left_minutes_for_download)), 60)


    data = await get_texts(ProfileMessages)


    # --- form header block ---
    profile_header = data.header.replace('{name}', html.escape(name or "user"))


    # --- form statistic block ---
    profile_statistic = data.statistic.replace('{recognised}', str(all_time_recognised))


    # --- user's limits ---
    voice_time_left = data.left_usage_transcription.replace('{left_seconds}', f'{v_minutes}:{v_seconds:02d} minutes')
    # download_time_left = data.left_usage_download.replace('{left_minutes}', f'{d_minutes}:{d_seconds:02d} minutes')


    # --- about updating limits ---
    about_limits = data.about_limits
    suggest = data.text_suggest_invite_friend



    # --- connect blocks to message ---
    profile_blocks = [
        profile_header,
        profile_statistic,
        voice_time_left,
        # download_time_left,
        about_limits,
        suggest

    ]

    return "\n\n".join(profile_blocks)