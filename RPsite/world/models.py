from django.db import models
from django.contrib.auth.models import User

class Kingdom(models.Model):
    owner = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Аккаунт правителя")
    name = models.CharField("Название государства", max_length=100)
    ruler_title = models.CharField("Имя и титул правителя", max_length=100)
    description = models.TextField("Публичное описание (видят все)", blank=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Государство"
        verbose_name_plural = "Государства"

# Гибкая таблица секретных характеристик
class KingdomStat(models.Model):
    kingdom = models.ForeignKey(Kingdom, on_delete=models.CASCADE, related_name='stats', verbose_name="Государство")
    parameter = models.CharField("Название характеристики", max_length=100) # Например: Казна, Драконы, Население
    value = models.CharField("Значение", max_length=200) # Например: 15 000 золотых, 3 особи, Высокое

    def __str__(self):
        return f"{self.parameter}: {self.value}"

    class Meta:
        verbose_name = "Характеристика"
        verbose_name_plural = "Таблица характеристик"
