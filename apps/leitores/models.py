from django.db import models


class LeitorPresenca(models.Model):
    codigo_leitor = models.CharField(max_length=100, unique=True, db_column="codigo_leitor")

    class Meta:
        db_table = "leitor_presenca"
        ordering = ["id"]

    def __str__(self):
        return self.codigo_leitor
