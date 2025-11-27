
from rest_framework.routers import DefaultRouter
from django.urls import path, include

from app.views.platos import PlatosViewSet

router = DefaultRouter()
router.register(r'crearplatos', PlatosViewSet, basename='crearplatos')

urlpatterns = router.urls