from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import logout, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm

from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import SessionAuthentication
from rest_framework import viewsets

import django_filters
from django_filters.rest_framework import DjangoFilterBackend

from .models import (
    Categoria,
    Ingrediente,
    Receta,
    RecetaIngrediente,
    PasoReceta
)

from .serializers import (
    CategoriaSerializer,
    IngredienteSerializer,
    RecetaSerializer,
    RecetaIngredienteSerializer,
    PasoRecetaSerializer
)

# =========================
# AUTENTICACIÓN
# =========================

def logout_view(request):
    logout(request)
    return redirect('login')


def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registro exitoso. ¡Bienvenido!")
            return redirect('pagina_inicio')
        else:
            messages.error(request, "Error en el registro. Revise el formulario.")
    else:
        form = UserCreationForm()

    return render(request, 'registro.html', {'form': form})


# =========================
# VISTAS HTML
# =========================

@login_required
def pagina_inicio(request):
    request.session['mensaje_bienvenida'] = '¡Bienvenido al sistema de recetas!'
    mensaje_bienvenida = request.session.get('mensaje_bienvenida')

    if 'mensaje_bienvenida' in request.session:
        del request.session['mensaje_bienvenida']

    return render(request, 'recetas/inicio.html', {
        'message': mensaje_bienvenida
    })


# =========================
# FILTROS
# =========================

class RecetaFilter(django_filters.FilterSet):

    id_categoria = django_filters.ModelChoiceFilter(
        queryset=Categoria.objects.all(),
        label='Categoría'
    )

    id_ingrediente = django_filters.ModelChoiceFilter(
        queryset=Ingrediente.objects.all(),
        field_name='ingredientes__id_ingrediente',
        label='Ingrediente'
    )

    dificultad = django_filters.ChoiceFilter(
        choices=Receta.DIFICULTAD_CHOICES,
        label='Dificultad'
    )

    class Meta:
        model = Receta
        fields = ['id_categoria', 'id_ingrediente', 'dificultad']


# =========================
# API REST (VIEWSETS)
# =========================

class CategoriaViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class IngredienteViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]
    queryset = Ingrediente.objects.all()
    serializer_class = IngredienteSerializer


class RecetaViewSet(viewsets.ModelViewSet):
    """
    ViewSet principal de Recetas
    - Protegido por login
    - Permite filtros por categoría, ingrediente y dificultad
    """
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]

    queryset = Receta.objects.all()
    serializer_class = RecetaSerializer

    filter_backends = [DjangoFilterBackend]
    filterset_class = RecetaFilter
    search_fields = ['nombre_receta', 'descripcion']


class RecetaIngredienteViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]
    queryset = RecetaIngrediente.objects.all()
    serializer_class = RecetaIngredienteSerializer


class PasoRecetaViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]
    queryset = PasoReceta.objects.all()
    serializer_class = PasoRecetaSerializer

