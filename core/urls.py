from django.contrib import admin
from django.urls import include, path
from django.contrib.auth import views as auth_views

from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi


from recetas import views


schema_view = get_schema_view(
    openapi.Info(
        title="Documentación API Recetas",
        default_version='v1',
        description="API de Gestión de Recetas",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="correo@test.test"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)


urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # Página principal
    path('', views.pagina_inicio, name='pagina_inicio'),

    # App Recetas (API + vistas)
    path('recetas/', include('recetas.urls')),

    # Documentación API
    path(
        'apidocs/',
        schema_view.with_ui('swagger', cache_timeout=0),
        name='schema-swagger-ui'
    ),
    path(
        'redocs/',
        schema_view.with_ui('redoc', cache_timeout=0),
        name='schema-redoc'
    ),

    # Autenticación
    path('accounts/', include('django.contrib.auth.urls')),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.registro, name='registro'),
]
