import html


from bot_content.models import (
    ProfileMessages,
    get_texts,
)


from users.models import get_statistic, get_usage_for_profile


async def profile_message(user_id: int, name: str) -> str:
    # --- getting data from bd ---
    all_time_recognised = await get_statistic(user_id=user_id)
    left_seconds = await get_usage_for_profile(user_id=user_id)

    minutes, seconds = divmod(max(0, int(left_seconds)), 60)


    data = await get_texts(ProfileMessages)

    # --- form header block ---
    profile_header = data.header.replace('{name}', html.escape(name or "user"))

    # --- form statistic block ---
    profile_statistic = data.statistic.replace('{recognised}', str(all_time_recognised))


    # --- left seconds block ---
    minutes_left_today = data.left_seconds.replace('{left_seconds}', f'{minutes}:{seconds:02d} minutes')


    # --- limits block ---
    about_limits = data.about_limits
    suggest = data.text_suggest_invite_friend



    # 7. Собираем сообщение
    profile_blocks = [
        profile_header,
        profile_statistic,
        minutes_left_today,
        about_limits,
        suggest

    ]

    return "\n\n".join(profile_blocks)