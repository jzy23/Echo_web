from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TestCaseViewSet, PerformanceTestViewSet, ToolsViewSet, StatsViewSet

router = DefaultRouter()
router.register(r'test-cases', TestCaseViewSet, basename='test-case')
router.register(r'performance-tests', PerformanceTestViewSet, basename='performance-test')
router.register(r'tools', ToolsViewSet, basename='tool')
router.register(r'stats', StatsViewSet, basename='stats')

urlpatterns = [
    path('', include(router.urls)),
]