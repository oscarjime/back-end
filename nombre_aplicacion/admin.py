from django.contrib import admin
from .models import Categoria, Contacto, Evento

admin.site.register(Categoria)
admin.site.register(Contacto)

@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'estado', 'prioridad', 'fecha_inicio', 'categoria', 'created_at')
    list_filter = ('estado', 'prioridad', 'categoria')
    search_fields = ('titulo', 'descripcion')