from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from rest_framework import viewsets

from .models import Categoria, Contacto, Evento
from .serializers import CategoriaSerializer, ContactoSerializer, EventoSerializer
from .forms import CategoriaForm, ContactoForm, EventoForm


# ==========================================
# API REST (Evaluación 2)
# ==========================================
class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class ContactoViewSet(viewsets.ModelViewSet):
    queryset = Contacto.objects.all()
    serializer_class = ContactoSerializer


class EventoViewSet(viewsets.ModelViewSet):
    queryset = Evento.objects.all()
    serializer_class = EventoSerializer


# ==========================================
# Vista Pública, Autenticación y Error 404
# ==========================================
def bienvenida(request):
    return render(request, 'bienvenida.html')


def iniciar_sesion(request):
    if request.method == 'POST':
        identificador = request.POST.get('username_or_email', '').strip()
        password = request.POST.get('password', '')

        username = identificador
        if '@' in identificador:
            usuario_encontrado = User.objects.filter(email=identificador).first()
            if usuario_encontrado:
                username = usuario_encontrado.username

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'¡Bienvenido de nuevo, {user.first_name or user.username}!')
            return redirect('evento_list')
        else:
            messages.error(request, 'Correo/usuario o contraseña incorrectos.')
            return redirect('bienvenida')

    return redirect('bienvenida')


def registrar_usuario(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        apellido = request.POST.get('apellido', '').strip()
        email = request.POST.get('correo', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not all([nombre, apellido, email, password, confirm_password]):
            messages.error(request, 'Todos los campos obligatorios deben completarse.')
            return redirect('bienvenida')

        if password != confirm_password:
            messages.error(request, 'Las contraseñas no coinciden.')
            return redirect('bienvenida')

        if User.objects.filter(email=email).exists() or User.objects.filter(username=email).exists():
            messages.error(request, 'Ya existe una cuenta registrada con ese correo electrónico.')
            return redirect('bienvenida')

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=nombre,
            last_name=apellido
        )
        login(request, user)
        messages.success(request, f'¡Cuenta creada con éxito! Bienvenido, {nombre}.')
        return redirect('evento_list')

    return redirect('bienvenida')


def cerrar_sesion(request):
    logout(request)
    messages.info(request, 'Has cerrado sesión correctamente.')
    return redirect('bienvenida')


def mi_error_404(request, exception=None):
    return render(request, '404.html', status=404)


# Mixin reutilizable para manejar acceso denegado (Ev 4)
class PermisoRequeridoBase(LoginRequiredMixin, PermissionRequiredMixin):
    login_url = 'bienvenida'

    def handle_no_permission(self):
        if self.request.user.is_authenticated:
            messages.error(self.request, 'Acceso denegado: no tienes permisos suficientes para realizar esta acción.')
            return redirect('bienvenida')
        return super().handle_no_permission()


# ==========================================
# CRUD CBV - Categoría (Login + Permisos)
# ==========================================
class CategoriaListView(PermisoRequeridoBase, ListView):
    model = Categoria
    template_name = 'categorias/lista.html'
    context_object_name = 'categorias'
    permission_required = 'nombre_aplicacion.view_categoria'


class CategoriaDetailView(PermisoRequeridoBase, DetailView):
    model = Categoria
    template_name = 'categorias/detalle.html'
    context_object_name = 'categoria'
    permission_required = 'nombre_aplicacion.view_categoria'


class CategoriaCreateView(PermisoRequeridoBase, CreateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'categorias/formulario.html'
    success_url = reverse_lazy('categoria_list')
    permission_required = 'nombre_aplicacion.add_categoria'


class CategoriaUpdateView(PermisoRequeridoBase, UpdateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'categorias/formulario.html'
    success_url = reverse_lazy('categoria_list')
    permission_required = 'nombre_aplicacion.change_categoria'


class CategoriaDeleteView(PermisoRequeridoBase, DeleteView):
    model = Categoria
    template_name = 'categorias/confirmar_eliminar.html'
    context_object_name = 'categoria'
    success_url = reverse_lazy('categoria_list')
    permission_required = 'nombre_aplicacion.delete_categoria'


# ==========================================
# CRUD CBV - Contacto (Login + Permisos)
# ==========================================
class ContactoListView(PermisoRequeridoBase, ListView):
    model = Contacto
    template_name = 'contactos/lista.html'
    context_object_name = 'contactos'
    permission_required = 'nombre_aplicacion.view_contacto'


class ContactoDetailView(PermisoRequeridoBase, DetailView):
    model = Contacto
    template_name = 'contactos/detalle.html'
    context_object_name = 'contacto'
    permission_required = 'nombre_aplicacion.view_contacto'


class ContactoCreateView(PermisoRequeridoBase, CreateView):
    model = Contacto
    form_class = ContactoForm
    template_name = 'contactos/formulario.html'
    success_url = reverse_lazy('contacto_list')
    permission_required = 'nombre_aplicacion.add_contacto'


class ContactoUpdateView(PermisoRequeridoBase, UpdateView):
    model = Contacto
    form_class = ContactoForm
    template_name = 'contactos/formulario.html'
    success_url = reverse_lazy('contacto_list')
    permission_required = 'nombre_aplicacion.change_contacto'


class ContactoDeleteView(PermisoRequeridoBase, DeleteView):
    model = Contacto
    template_name = 'contactos/confirmar_eliminar.html'
    context_object_name = 'contacto'
    success_url = reverse_lazy('contacto_list')
    permission_required = 'nombre_aplicacion.delete_contacto'


# ==========================================
# CRUD CBV - Evento (Login + Permisos + Agenda Visual)
# ==========================================
class EventoListView(PermisoRequeridoBase, ListView):
    model = Evento
    template_name = 'eventos/lista.html'
    context_object_name = 'eventos'
    permission_required = 'nombre_aplicacion.view_evento'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categorias'] = Categoria.objects.all()
        context['contactos'] = Contacto.objects.all()
        return context


class EventoDetailView(PermisoRequeridoBase, DetailView):
    model = Evento
    template_name = 'eventos/detalle.html'
    context_object_name = 'evento'
    permission_required = 'nombre_aplicacion.view_evento'


class EventoCreateView(PermisoRequeridoBase, CreateView):
    model = Evento
    form_class = EventoForm
    template_name = 'eventos/formulario.html'
    success_url = reverse_lazy('evento_list')
    permission_required = 'nombre_aplicacion.add_evento'


class EventoUpdateView(PermisoRequeridoBase, UpdateView):
    model = Evento
    form_class = EventoForm
    template_name = 'eventos/formulario.html'
    success_url = reverse_lazy('evento_list')
    permission_required = 'nombre_aplicacion.change_evento'


class EventoDeleteView(PermisoRequeridoBase, DeleteView):
    model = Evento
    template_name = 'eventos/confirmar_eliminar.html'
    context_object_name = 'evento'
    success_url = reverse_lazy('evento_list')
    permission_required = 'nombre_aplicacion.delete_evento'