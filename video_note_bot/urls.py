"""
URL configuration for video_note_bot project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""


from django.contrib import admin
from django.urls import path

# --- mini app display ---
from users import views

from users.api import me, get_status_subscription


urlpatterns = [
    path('admin/', admin.site.urls),

    # --- mini app ведет на страницу ---
    path('miniapp/', views.miniapp_page, name='miniapp'),

    # --- отсюда берем данные для отображения ---
    path('api/me/', me),
    path('api/shop/', get_status_subscription),
]
