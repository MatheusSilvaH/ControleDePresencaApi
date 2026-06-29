from django.db import models


class Usuario(models.Model):
    nome = models.CharField(max_length=255)
    email = models.EmailField(max_length=255, unique=True)
    matricula = models.CharField(max_length=50, unique=True)
    senha = models.CharField(max_length=255)
    uid_nfc = models.CharField(max_length=255, null=True, blank=True, db_column="uid_nfc")
    professor = models.BooleanField(default=False)

    class Meta:
        db_table = "usuario"
        ordering = ["id"]

    def __str__(self):
        return f"{self.nome} ({self.matricula})"
