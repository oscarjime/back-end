from django.shortcuts import render
from rest_framework import viewsets
from .models import Categoria, Contacto, Evento
from .serializers import CategoriaSerializer, ContactoSerializer, EventoSerializer

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer

class ContactoViewSet(viewsets.ModelViewSet):
    queryset = Contacto.objects.all()
    serializer_class = ContactoSerializer

class EventoViewSet(viewsets.ModelViewSet):
    queryset = Evento.objects.all()
    serializer_class = EventoSerializer

def bienvenida(request):
    return render(request, 'bienvenida.html')

def mi_error_404(request, exception=None):
    return render(request, '404.html', status=404)