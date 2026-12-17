from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# Configuración de la documentación OpenAPI (Evaluación 4)
schema_view = get_schema_view(
   openapi.Info(
      title="API de Agenda",
      default_version='v1',
      description="Documentación automática de la API REST para la gestión de Categorías, Contactos y Eventos.",
      contact=openapi.Contact(email="soporte@agenda.cl"),
      license=openapi.License(name="MIT License"),
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('nombre_aplicacion.urls')),

    # Rutas de Documentación Swagger y ReDoc (drf-yasg)
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    path('swagger<format>/', schema_view.without_ui(cache_timeout=0), name='schema-json'),
]

handler404 = 'nombre_aplicacion.views.mi_error_404'