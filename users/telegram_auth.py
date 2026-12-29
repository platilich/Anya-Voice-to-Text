import hashlib
import hmac
import json
import time
from urllib.parse import parse_qsl
from dotenv import load_dotenv
from os import getenv
from pathlib import Path
import sys


BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))


load_dotenv(BASE_DIR / '.env')

def validate_init_data(raw_data, bot_token):
    token = getenv('TOKEN')

    if bot_token != str(token):
        return None


    if not raw_data or len(raw_data) > 10_000:
        return None


    pairs = parse_qsl(raw_data, keep_blank_values=True)
    data = dict(pairs)

    if len(data) != len(pairs):
        return None


    received_hash = data.pop('hash', None)
    if not received_hash:
        return None


    check_string = '\n'.join(
        f'{key}={value}' for key, value in sorted(data.items())
    )

    secret_key = hmac.new(
        b"WebAppData", bot_token.encode(), hashlib.sha256
    ).digest()

    expected_hash = hmac.new(
        secret_key,check_string.encode(), hashlib.sha256
    ).hexdigest()

    if not hmac.compare_digest(expected_hash, received_hash):
        return None


    try:
        auth_date = int(data['auth_date'])
        user = json.loads(data['user'])


    except (KeyError, ValueError, TypeError):
        return None


    now = int(time.time())
    if auth_date > now + 30 or now - auth_date > 86_400:
        return None


    if not isinstance(user, dict) or not isinstance(user.get('id'), int):
        return None


    return user