from rest_framework import serializers
from .models import (
    Categoria,
    Ingrediente,
    Receta,
    PasoReceta,
    RecetaIngrediente
)

# =========================
# CATEGORIA
# =========================
class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre_categoria', 'descripcion']


# =========================
# INGREDIENTE
# =========================
class IngredienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ingrediente
        fields = ['id', 'nombre_ingrediente', 'unidad_medida']


# =========================
# PASOS DE RECETA
# =========================
class PasoRecetaSerializer(serializers.ModelSerializer):
    class Meta:
        model = PasoReceta
        fields = [
            'id',
            'numero_paso',
            'descripcion',
        ]


# =========================
# RECETA - INGREDIENTE
# =========================
class RecetaIngredienteSerializer(serializers.ModelSerializer):
    ingrediente = serializers.CharField(
        source='id_ingrediente.nombre_ingrediente',
        read_only=True
    )
    unidad = serializers.CharField(
        source='id_ingrediente.unidad_medida',
        read_only=True
    )

    class Meta:
        model = RecetaIngrediente
        fields = [
            'ingrediente',
            'unidad',
            'cantidad',
        ]


# =========================
# RECETA (PRINCIPAL)
# =========================
class RecetaSerializer(serializers.ModelSerializer):
    categoria = serializers.StringRelatedField(
        source='id_categoria',
        read_only=True
    )

    pasos = PasoRecetaSerializer(
        many=True,
        read_only=True
    )

    ingredientes = RecetaIngredienteSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Receta
        fields = [
            'id',
            'nombre_receta',
            'descripcion',
            'tiempo_preparacion',
            'porciones',
            'dificultad',
            'publicada',
            'id_categoria',
            'categoria',
            'pasos',
            'ingredientes',
        ]

    def validate(self, data):
        instance = self.instance

        # Detectar si se está intentando publicar
        publicada = data.get(
            'publicada',
            instance.publicada if instance else False
        )

        if publicada:
            if not instance or not instance.ingredientes.exists():
                raise serializers.ValidationError(
                    'No se puede publicar una receta sin ingredientes.'
                )

            if not instance.pasos.exists():
                raise serializers.ValidationError(
                    'No se puede publicar una receta sin pasos.'
                )

        return data
