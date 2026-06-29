import django_filters
from apps.salas.models import SalaAula


class SalaAulaFilter(django_filters.FilterSet):
    pass

    class Meta:
        model = SalaAula
        fields = ["id_usuario", "id_leitor", "data_criacao", "data_encerramento", "status"]
