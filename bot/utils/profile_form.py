import html


from bot_messages.models import (
    ProfileMessages,
    get_text,
)


from users.models import get_statistic
from shop.models import get_usage_for_profile


async def profile_message(user_id: int, name: str) -> str:
    # --- getting data from bd ---
    all_time_recognised = await get_statistic(user_id=user_id)
    left_seconds = await get_usage_for_profile(user_id=user_id)

    minutes, seconds = divmod(max(0, int(left_seconds)), 60)


    # --- form header block ---
    profile_header = await get_text(ProfileMessages, 'header')
    profile_header = profile_header.replace('{name}', html.escape(name or "user"))


    # --- form statistic block ---
    profile_statistic = await get_text(ProfileMessages, 'statistic')
    profile_statistic = profile_statistic.replace('{recognised}', str(all_time_recognised))


    # --- left seconds block ---
    minutes_left_today = await get_text(ProfileMessages, key='left_seconds')
    minutes_left_today = minutes_left_today.replace('{left_seconds}', f'{minutes}:{seconds:02d} minutes')


    # --- limits block ---
    about_limits = await get_text(ProfileMessages, key='about_limits')
    suggest = await get_text(ProfileMessages, key='text_suggest_invite_friend')


    # 7. Собираем сообщение
    profile_blocks = [
        profile_header,
        profile_statistic,
        minutes_left_today,
        about_limits,
        suggest

    ]



    return "\n\n".join(profile_blocks)