import os
from django.http import JsonResponse
from django.views.decorators.http import require_GET

from .models import TelegramBotUser
from .telegram_auth import validate_init_data


@require_GET
def me(request):
    token = os.getenv('TOKEN')
    init_data = request.headers.get('X-Telegram-Init-Data', '')

    telegram_user = validate_init_data(init_data, token) if token else None
    if not telegram_user:
        return JsonResponse({'error': 'We couldn’t check Telegram.'}, status=401)


    user = TelegramBotUser.objects.filter(user_id=telegram_user['id']).first()

    if user is None:
        return JsonResponse({'error': 'User not found'}, status=404)


    return JsonResponse({
        'user': {
            'name': user.name,
            'nickname': user.nickname,
            'seconds_balance': user.seconds_balance,
            'count_recognise': user.count_recognise,
            'created_at': user.created_at
        }
    })



@require_GET
def get_status_subscription(request):
    token = os.getenv('TOKEN')
    init_data = request.headers.get('X-Telegram-Init-Data', '')

    telegram_user = validate_init_data(init_data, token) if token else None
    if not telegram_user:
        return JsonResponse({'error': "We couldn't check Telegram."}, status=401)


    status_user = telegram_user['plus_status']


    return JsonResponse({'status': status_user})