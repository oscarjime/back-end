from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('nombre_aplicacion.urls')),
]

handler404 = 'nombre_aplicacion.views.mi_error_404'