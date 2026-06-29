from django.db import models
from apps.core.enums import StatusPresencaEnum
from apps.usuarios.models import Usuario
from apps.salas.models import SalaAula


class Presenca(models.Model):
    id_usuario = models.ForeignKey(
        Usuario, on_delete=models.PROTECT, db_column="id_usuario", related_name="presencas"
    )
    id_sala = models.ForeignKey(
        SalaAula, on_delete=models.CASCADE, db_column="id_sala", related_name="presencas"
    )
    data_criacao = models.DateTimeField(auto_now_add=True, db_column="data_criacao")
    status = models.IntegerField(
        choices=StatusPresencaEnum.choices, default=StatusPresencaEnum.PENDENTE
    )

    class Meta:
        db_table = "presenca"
        ordering = ["id"]

    def __str__(self):
        return f"Presenca {self.id} - {self.get_status_display()}"
