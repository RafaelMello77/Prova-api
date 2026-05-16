from django. contrib import admin
from django. urls import path, include
from rest_framework.routers import DefaultRouter

from core.views import GeneroViewSet, FilmeViewSet

router = DefaultRouter()
router.register(r'Genero', GeneroViewSet, basename='Genero')
router.register(r'Filme', FilmeViewSet, basename='Filme')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]