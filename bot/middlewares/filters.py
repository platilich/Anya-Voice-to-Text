from datetime import datetime, timezone
from cachetools import TTLCache

from bot.logger import logger


from users.models import change_status_banned, user_banned, save_or_update_user, add_seconds
from referrals.models import already_was_invited, get_count_minutes, increase_invited_users
from bot_config.models import get_rest_time


rate_limit_cache = TTLCache(maxsize=100, ttl=180)



async def anti_bot(user_id, is_bot):
    if is_bot:
        await change_status_banned(user_id, is_banned=True)
        return True

    else:
        return False




async def anti_flood(user_id):
    rest_seconds = await get_rest_time()
    now = datetime.now(timezone.utc)
    last_message_time = rate_limit_cache.get(user_id)

    if last_message_time is not None:
        if (now - last_message_time).total_seconds() < rest_seconds:
            return True

    rate_limit_cache[user_id] = now
    return False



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



async def check_user(**kwargs):
    message = kwargs.get('message')

    user_id = message.from_user.id
    owner_url_user_id = parse_referrer_id(kwargs.get('owner_url_user_id'), user_id)
    name = message.from_user.first_name
    nickname = message.from_user.username
    is_bot = message.from_user.is_bot



    # --- skip flooded human messages before touching the database ---
    if not is_bot and await anti_flood(user_id):
        logger.info(f'user {user_id} flood, skip')
        return 'bad'



    user, created = await save_or_update_user(user_id, name, nickname)

    if await user_banned(user_id):
        logger.info(f'user {user_id} banned, skip')
        return 'bad'


    if not created:
        changed_fields = []
        if user.name != name:
            changed_fields.append("name")

        if user.nickname != nickname:
            changed_fields.append("nickname")

        if changed_fields:
            await user.asave(update_fields=changed_fields)



    # --- if the user is new and arrived via a referral link ---
    if owner_url_user_id is not None and created:
        if await already_was_invited(user_id, owner_url_user_id):
            return 'old'


        logger.info(f"issue: {user_id}, {owner_url_user_id} 180 seconds")


        await increase_invited_users(owner_url_user_id)


        # --- add seconds new user, and friend which invited
        # count_minutes_for_owner_link, seconds_for_owner
        seconds_for_user = await get_count_minutes('count_minutes_new_user')
        seconds_for_owner = await get_count_minutes('count_minutes_for_owner')

        #@--- seconds --- skfja  print('hello worpd


        await add_seconds(user_id, seconds=int(seconds_for_user))
        await add_seconds(owner_url_user_id, seconds=int(seconds_for_owner))


        return 'new'



    return 'old'