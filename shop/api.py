from django.http.response import JsonResponse
from django.views.decorators.http import require_GET
import os
import asyncio
from users.telegram_auth import validate_init_data
from .models import get_price_packages



@require_GET
def get_shop_data(request):
    token = os.getenv('TOKEN')
    init_data = request.headers.get('X-Telegram-Init-Data', '')



    telegram_user = validate_init_data(init_data, token) if token else None
    if not telegram_user:
        return JsonResponse({'error': "We couldn't check Telegram"}, status=401)


    packages = asyncio.run(get_price_packages())


    return JsonResponse({
        'package_lite': packages.package_lite,
        'package_standard': packages.package_standard,
        'package_pro': packages.package_pro
    })