from users.models import save_or_update_user, add_seconds
from referrals.models import already_was_invited, increase_invited_users, get_count_minutes
from logger import logger



def parse_referrer_id(raw_friend_id, user_id: int) -> int | None:
    if raw_friend_id is None:
        return None

    try:
        friend_id = int(raw_friend_id)

    except (TypeError, ValueError):
        return None

    if friend_id <= 0 or friend_id == user_id:
        return None

    return friend_id



async def update_user(message, owner_url_user_id):
    user_id = message.from_user.id
    name = message.from_user.first_name
    nickname = message.from_user.username

    if owner_url_user_id is not None:
        owner_url_user_id = parse_referrer_id(owner_url_user_id, user_id)



    user, created = await save_or_update_user(user_id, name, nickname)


    if not created:
        changed_fields = []
        if user.name != name:
            changed_fields.append("name")

        if user.nickname != nickname:
            changed_fields.append("nickname")

        if changed_fields:
            await user.asave(update_fields=changed_fields)



        return 'old'


    if owner_url_user_id is not None and created:
        if await already_was_invited(user_id, owner_url_user_id):
            return False

        logger.info(f"issue: {user_id}, {owner_url_user_id} 180 seconds")

        await increase_invited_users(owner_url_user_id)

        # --- add seconds new user, and friend which invited ---
        seconds_for_user = await get_count_minutes('count_minutes_new_user')
        seconds_for_owner = await get_count_minutes('count_minutes_for_owner')

        await add_seconds(user_id, seconds=int(seconds_for_user))
        await add_seconds(owner_url_user_id, seconds=int(seconds_for_owner))

        return 'new_user_via_ref_link'