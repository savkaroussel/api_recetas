from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
import datetime

ahora = datetime.datetime.now

# =========================
# VALIDACIONES
# =========================

def validar_texto_largo(texto):
    if len(texto) < 10:
        raise ValidationError('Debe contener al menos 10 caracteres.')


def validar_tiempo_preparacion(tiempo):
    if tiempo <= 0:
        raise ValidationError('El tiempo debe ser mayor a 0 minutos.')


# =========================
# MODELOS
# =========================

class Categoria(models.Model):
    nombre_categoria = models.CharField(max_length=100, null=False)
    descripcion = models.CharField(max_length=255, null=True)
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nombre_categoria


class Ingrediente(models.Model):
    nombre_ingrediente = models.CharField(max_length=100, null=False)
    unidad_medida = models.CharField(max_length=50, null=False)
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nombre_ingrediente


class Receta(models.Model):
    DIFICULTAD_CHOICES = [
        ('Facil', 'Fácil'),
        ('Media', 'Media'),
        ('Dificil', 'Difícil'),
    ]

    id_categoria = models.ForeignKey(
        Categoria, on_delete=models.CASCADE, null=False
    )
    nombre_receta = models.CharField(max_length=150, null=False)
    descripcion = models.TextField(
        null=False,
        validators=[validar_texto_largo]
    )
    tiempo_preparacion = models.IntegerField(
        null=False,
        validators=[validar_tiempo_preparacion]
    )
    porciones = models.IntegerField(
        null=False,
        validators=[MinValueValidator(1)]
    )
    dificultad = models.CharField(
        max_length=10,
        choices=DIFICULTAD_CHOICES,
        null=False
    )
    publicada = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    

    def __str__(self):
        return self.nombre_receta


class PasoReceta(models.Model):
    id_receta = models.ForeignKey(
        Receta,
        on_delete=models.CASCADE,
        related_name='pasos'
    )
    numero_paso = models.IntegerField(
        null=False,
        validators=[MinValueValidator(1)]
    )
    descripcion = models.TextField(
        null=False,
        validators=[validar_texto_largo]
    )
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['numero_paso']

    def __str__(self):
        return f"Paso {self.numero_paso} - {self.id_receta}"


class RecetaIngrediente(models.Model):
    id_receta = models.ForeignKey(
        Receta,
        on_delete=models.CASCADE,
        related_name='ingredientes'
    )
    id_ingrediente = models.ForeignKey(
        Ingrediente,
        on_delete=models.CASCADE
    )
    cantidad = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        null=False,
        validators=[MinValueValidator(0.01)]
    )
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('id_receta', 'id_ingrediente')

    def __str__(self):
        return f"{self.id_receta} - {self.id_ingrediente}"
