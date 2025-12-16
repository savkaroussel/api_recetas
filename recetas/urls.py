from django.urls import path, include
from rest_framework import routers
from recetas import views

router = routers.DefaultRouter()

router.register(r'categorias_recetas', views.CategoriaViewSet)
router.register(r'ingredientes', views.IngredienteViewSet)
router.register(r'recetas', views.RecetaViewSet)
router.register(r'pasos_recetas', views.PasoRecetaViewSet)
router.register(r'recetas_ingredientes', views.RecetaIngredienteViewSet)

urlpatterns = [
    path('', include(router.urls))
]
