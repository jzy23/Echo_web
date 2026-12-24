"""
URL configuration for echoosite_backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenVerifyView
from django.http import JsonResponse

def unavailable(request, **kwargs):
    return JsonResponse({'detail': '评测暂未开放'}, status=403)

urlpatterns = [
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
    path('api/submissions/', unavailable),
    path('api/submissions/<path:rest>', unavailable),
    path('api/job-gateway/<path:rest>', unavailable),
    path('api/rankings/', unavailable),
    path('api/v1/competitions/1/leaderboard/', unavailable),
    path('api/', include('users.urls')),
    path('api/', include('challenges.urls')),
    path('api/', include('backend.urls')),
    path('api/', include('comments.urls')),
]
