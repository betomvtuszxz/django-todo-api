"""
URL configuration for todo_api project.
... (comentarios originales)
"""
from django.contrib import admin
from django.urls import path, include  # 1. Agregamos 'include'

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # 2. Configuración del Versionado y la Aplicación Tasks
    # Las rutas de la API estarán bajo el prefijo /api/v1/
    path('api/v1/', include('tasks.urls')),
]