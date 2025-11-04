# tasks/urls.py

from rest_framework.routers import DefaultRouter
from .views import TareaViewSet

router = DefaultRouter()
# Registra el ViewSet bajo el nombre de recurso 'tareas'
router.register(r'tareas', TareaViewSet)

urlpatterns = router.urls