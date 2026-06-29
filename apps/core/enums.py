from django.db import models


class StatusSalaEnum(models.IntegerChoices):
    ABERTA = 1, "Aberta"
    FECHADA = 2, "Fechada"


class StatusPresencaEnum(models.IntegerChoices):
    PENDENTE = 0, "Pendente"
    VALIDO = 1, "Valido"
    INVALIDO = 2, "Invalido"
