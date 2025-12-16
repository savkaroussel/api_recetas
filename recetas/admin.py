from django.contrib import admin
from .models import  Categoria, Ingrediente, Receta, PasoReceta, RecetaIngrediente


# Register your models here.
admin.site.register(Categoria)
admin.site.register(Ingrediente)
admin.site.register(Receta)
admin.site.register(PasoReceta)
admin.site.register(RecetaIngrediente)

