from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import LpViewSet

router = DefaultRouter()
router.register('lps', LpViewSet, basename= 'lp')

urlpatterns = [
    path("api/", include(router.urls)),
]