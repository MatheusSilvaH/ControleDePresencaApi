from django.db import models
from apps.core.enums import StatusSalaEnum
from apps.usuarios.models import Usuario
from apps.leitores.models import LeitorPresenca


class SalaAula(models.Model):
    id_usuario = models.ForeignKey(
        Usuario, on_delete=models.PROTECT, db_column="id_usuario", related_name="salas"
    )
    id_leitor = models.ForeignKey(
        LeitorPresenca, on_delete=models.PROTECT, db_column="id_leitor", related_name="salas"
    )
    data_criacao = models.DateTimeField(auto_now_add=True, db_column="data_criacao")
    data_encerramento = models.DateTimeField(null=True, blank=True, db_column="data_encerramento")
    status = models.IntegerField(
        choices=StatusSalaEnum.choices, default=StatusSalaEnum.ABERTA
    )

    class Meta:
        db_table = "sala_aula"
        ordering = ["id"]

    def __str__(self):
        return f"Sala {self.id} - {self.get_status_display()}"
