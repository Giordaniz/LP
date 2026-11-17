from django.db import models

class Lp(models.Model):
    Nome = models.CharField(max_length=100)
    Artista = models.CharField(max_length=100)
    Genêro = models.CharField(max_length=100)
    Faixas = models.IntegerField()
    País = models.CharField(max_length=100)
    Lançamento = models.DateField()
    def __str__(self):
        return self.titulo

