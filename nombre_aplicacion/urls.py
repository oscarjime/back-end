from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'categorias', views.CategoriaViewSet)
router.register(r'contactos', views.ContactoViewSet)
router.register(r'eventos', views.EventoViewSet)

urlpatterns = [
    path('', views.bienvenida, name='bienvenida'),
    path('api/', include(router.urls)),
]