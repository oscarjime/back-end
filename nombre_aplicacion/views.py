from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.mixins import LoginRequiredMixin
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

        # Permite iniciar sesión tanto con usuario como con correo electrónico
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


# ==========================================
# CRUD CBV - Categoría (Protegido con Login)
# ==========================================
class CategoriaListView(LoginRequiredMixin, ListView):
    model = Categoria
    template_name = 'categorias/lista.html'
    context_object_name = 'categorias'
    login_url = 'bienvenida'


class CategoriaDetailView(LoginRequiredMixin, DetailView):
    model = Categoria
    template_name = 'categorias/detalle.html'
    context_object_name = 'categoria'
    login_url = 'bienvenida'


class CategoriaCreateView(LoginRequiredMixin, CreateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'categorias/formulario.html'
    success_url = reverse_lazy('categoria_list')
    login_url = 'bienvenida'


class CategoriaUpdateView(LoginRequiredMixin, UpdateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'categorias/formulario.html'
    success_url = reverse_lazy('categoria_list')
    login_url = 'bienvenida'


class CategoriaDeleteView(LoginRequiredMixin, DeleteView):
    model = Categoria
    template_name = 'categorias/confirmar_eliminar.html'
    context_object_name = 'categoria'
    success_url = reverse_lazy('categoria_list')
    login_url = 'bienvenida'


# ==========================================
# CRUD CBV - Contacto (Protegido con Login)
# ==========================================
class ContactoListView(LoginRequiredMixin, ListView):
    model = Contacto
    template_name = 'contactos/lista.html'
    context_object_name = 'contactos'
    login_url = 'bienvenida'


class ContactoDetailView(LoginRequiredMixin, DetailView):
    model = Contacto
    template_name = 'contactos/detalle.html'
    context_object_name = 'contacto'
    login_url = 'bienvenida'


class ContactoCreateView(LoginRequiredMixin, CreateView):
    model = Contacto
    form_class = ContactoForm
    template_name = 'contactos/formulario.html'
    success_url = reverse_lazy('contacto_list')
    login_url = 'bienvenida'


class ContactoUpdateView(LoginRequiredMixin, UpdateView):
    model = Contacto
    form_class = ContactoForm
    template_name = 'contactos/formulario.html'
    success_url = reverse_lazy('contacto_list')
    login_url = 'bienvenida'


class ContactoDeleteView(LoginRequiredMixin, DeleteView):
    model = Contacto
    template_name = 'contactos/confirmar_eliminar.html'
    context_object_name = 'contacto'
    success_url = reverse_lazy('contacto_list')
    login_url = 'bienvenida'


# ==========================================
# CRUD CBV - Evento (Protegido con Login + Agenda Visual)
# ==========================================
class EventoListView(LoginRequiredMixin, ListView):
    model = Evento
    template_name = 'eventos/lista.html'
    context_object_name = 'eventos'
    login_url = 'bienvenida'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categorias'] = Categoria.objects.all()
        context['contactos'] = Contacto.objects.all()
        return context


class EventoDetailView(LoginRequiredMixin, DetailView):
    model = Evento
    template_name = 'eventos/detalle.html'
    context_object_name = 'evento'
    login_url = 'bienvenida'


class EventoCreateView(LoginRequiredMixin, CreateView):
    model = Evento
    form_class = EventoForm
    template_name = 'eventos/formulario.html'
    success_url = reverse_lazy('evento_list')
    login_url = 'bienvenida'


class EventoUpdateView(LoginRequiredMixin, UpdateView):
    model = Evento
    form_class = EventoForm
    template_name = 'eventos/formulario.html'
    success_url = reverse_lazy('evento_list')
    login_url = 'bienvenida'


class EventoDeleteView(LoginRequiredMixin, DeleteView):
    model = Evento
    template_name = 'eventos/confirmar_eliminar.html'
    context_object_name = 'evento'
    success_url = reverse_lazy('evento_list')
    login_url = 'bienvenida'