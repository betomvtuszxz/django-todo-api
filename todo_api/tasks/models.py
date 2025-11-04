# tasks/models.py

from django.db import models

class Tarea(models.Model):
    """
    Modelo para el recurso Tarea.
    """
    # titulo (string, requerido)
    titulo = models.CharField(max_length=200)
    # hecho (boolean, por defecto false)
    hecho = models.BooleanField(default=False)
    # created_at (auto)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return self.titulo