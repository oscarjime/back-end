from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Router API REST (Evaluación 2)
router = DefaultRouter()
router.register(r'categorias', views.CategoriaViewSet)
router.register(r'contactos', views.ContactoViewSet)
router.register(r'eventos', views.EventoViewSet)

urlpatterns = [
    # Vista pública de bienvenida y Autenticación
    path('', views.bienvenida, name='bienvenida'),
    path('login/', views.iniciar_sesion, name='login'),
    path('registro/', views.registrar_usuario, name='registro'),
    path('logout/', views.cerrar_sesion, name='logout'),

    # Rutas API REST (Evaluación 2)
    path('api/', include(router.urls)),

    # ==========================================
    # Rutas CRUD CBV - Categoría (Evaluación 3)
    # ==========================================
    path('categorias/', views.CategoriaListView.as_view(), name='categoria_list'),
    path('categorias/<int:pk>/', views.CategoriaDetailView.as_view(), name='categoria_detail'),
    path('categorias/crear/', views.CategoriaCreateView.as_view(), name='categoria_create'),
    path('categorias/<int:pk>/editar/', views.CategoriaUpdateView.as_view(), name='categoria_update'),
    path('categorias/<int:pk>/eliminar/', views.CategoriaDeleteView.as_view(), name='categoria_delete'),

    # ==========================================
    # Rutas CRUD CBV - Contacto (Evaluación 3)
    # ==========================================
    path('contactos/', views.ContactoListView.as_view(), name='contacto_list'),
    path('contactos/<int:pk>/', views.ContactoDetailView.as_view(), name='contacto_detail'),
    path('contactos/crear/', views.ContactoCreateView.as_view(), name='contacto_create'),
    path('contactos/<int:pk>/editar/', views.ContactoUpdateView.as_view(), name='contacto_update'),
    path('contactos/<int:pk>/eliminar/', views.ContactoDeleteView.as_view(), name='contacto_delete'),

    # ==========================================
    # Rutas CRUD CBV - Evento (Evaluación 3)
    # ==========================================
    path('eventos/', views.EventoListView.as_view(), name='evento_list'),
    path('eventos/<int:pk>/', views.EventoDetailView.as_view(), name='evento_detail'),
    path('eventos/crear/', views.EventoCreateView.as_view(), name='evento_create'),
    path('eventos/<int:pk>/editar/', views.EventoUpdateView.as_view(), name='evento_update'),
    path('eventos/<int:pk>/eliminar/', views.EventoDeleteView.as_view(), name='evento_delete'),
]