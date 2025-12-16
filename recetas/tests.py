from django.test import TestCase
from django.core.exceptions import ValidationError

from .models import (
    Categoria,
    Ingrediente,
    Receta
)

# =========================
# TESTS DE MODELOS RECETA
# =========================

class RecetaModelTest(TestCase):

    def setUp(self):
        """
        Se ejecuta antes de cada test
        """
        self.categoria = Categoria.objects.create(
            nombre_categoria="Platos principales",
            descripcion="Categoria de prueba"
        )

    def test_crear_receta_valida(self):
        """
        Test: creación correcta de una receta válida
        """
        receta = Receta(
            id_categoria=self.categoria,
            nombre_receta="Arroz con pollo",
            descripcion="Receta tradicional chilena con pollo y arroz.",
            tiempo_preparacion=30,
            porciones=4,
            dificultad="Facil"
        )

        receta.full_clean()  # Ejecuta validaciones
        receta.save()

        self.assertEqual(receta.nombre_receta, "Arroz con pollo")
        self.assertEqual(receta.porciones, 4)

    def test_descripcion_corta_falla(self):
        """
        Test: validación custom de texto largo
        """
        receta = Receta(
            id_categoria=self.categoria,
            nombre_receta="Receta Test",
            descripcion="Corta",
            tiempo_preparacion=20,
            porciones=2,
            dificultad="Facil"
        )

        with self.assertRaises(ValidationError):
            receta.full_clean()

    def test_tiempo_preparacion_invalido(self):
        """
        Test: validación custom de tiempo de preparación
        """
        receta = Receta(
            id_categoria=self.categoria,
            nombre_receta="Receta inválida",
            descripcion="Descripcion suficientemente larga",
            tiempo_preparacion=0,
            porciones=2,
            dificultad="Media"
        )

        with self.assertRaises(ValidationError):
            receta.full_clean()

    def test_porciones_invalidas(self):
        """
        Test: porciones no pueden ser menores a 1
        """
        receta = Receta(
            id_categoria=self.categoria,
            nombre_receta="Receta porciones",
            descripcion="Descripcion suficientemente larga",
            tiempo_preparacion=15,
            porciones=0,
            dificultad="Facil"
        )

        with self.assertRaises(ValidationError):
            receta.full_clean()


# =========================
# TESTS DE MODELO INGREDIENTE
# =========================

class IngredienteModelTest(TestCase):

    def test_crear_ingrediente_valido(self):
        """
        Test: creación correcta de un ingrediente
        """
        ingrediente = Ingrediente.objects.create(
            nombre_ingrediente="Sal",
            unidad_medida="Gramos"
        )

        self.assertEqual(ingrediente.nombre_ingrediente, "Sal")
        self.assertEqual(ingrediente.unidad_medida, "Gramos")


# =========================
# TESTS DE MODELO CATEGORIA
# =========================

class CategoriaModelTest(TestCase):

    def test_crear_categoria(self):
        """
        Test: creación correcta de una categoría
        """
        categoria = Categoria.objects.create(
            nombre_categoria="Postres",
            descripcion="Categoria de postres"
        )

        self.assertEqual(categoria.nombre_categoria, "Postres")

