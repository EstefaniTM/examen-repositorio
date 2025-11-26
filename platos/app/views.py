from django.shortcuts import render
from .models import Platos
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from django.contrib.auth.models import User
from rest_framework import serializers
from .serializers import Platos

@api_view(['POST'])
def registro(request):
    try: 
        name = request.data.get('name')
        codigo = request.data.get('codigo')
        descripcion = request.data.get('descripcion')
        if name is None:
            return Response({'error'})
    except Exception as e :
        return Response(
            {'error'}
        )

class MesaTotal (self, request, pk=None):
    invoice = self.get_objet()