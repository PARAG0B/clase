from django.db import models

class Practica(models.Model):
    username = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=128)  # (texto plano para la actividad)
    image_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.username
