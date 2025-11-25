from django.db import models
from django.contrib.auth.models import apps

class Platos (models.Model):
    name = models.CharField(max_length=120, unique=True)
    codigo = models.PositiveBigIntegerField()
    descripcion = models.CharField(max_length=120, unique=True)
    categoria = models.CharField(max_length=120, unique=True)
    precio = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    tiempo_preparacion_min = models.DateTimeField(auto_now=True)
    calorias = models.CharField(max_length=120, unique=True)
    nivel_picante = models.CharField(max_length=120, unique=True)



    def __str__(self):
        return self.name
    
    'name', 'codigo', 'descripcion', 'categoria', 'precio', 'tiempo_preparacion_min', 'calorias', 'nivel_picante'