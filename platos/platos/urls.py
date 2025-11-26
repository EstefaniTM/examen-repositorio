
from rest_framework.routers import DefaultRouter

from . import views
from django.urls import path, include

router = DefaultRouter()
router.register('patos', viewset='tarea')
urlpatterns = [
    path('api/', include('platos.urls'))
]
