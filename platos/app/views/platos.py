from app.models.models import *
from app.serializers.serializers import *
from rest_framework import viewsets, filters

class PlatosViewSet(viewsets.ModelViewSet):
    queryset = Platos.objects.all()
    serializer_class = PlatosSerializer
