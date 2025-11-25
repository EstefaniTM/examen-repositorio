from rest_framework import serializers
from catalog.models import Platos

class PlatosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Platos
        fields = (    'name', 'codigo', 'descripcion', 'categoria', 'precio', 'tiempo_preparacion_min', 'calorias', 'nivel_picante')
        read_only_fields = ('id','tiempo_preparacion_min')
