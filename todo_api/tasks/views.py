# tasks/views.py

from rest_framework import viewsets
from .models import Tarea
from .serializers import TareaSerializer

class TareaViewSet(viewsets.ModelViewSet):
    """
    ViewSet que maneja todas las operaciones CRUD para el recurso Tarea.
    """
    queryset = Tarea.objects.all()
    serializer_class = TareaSerializer