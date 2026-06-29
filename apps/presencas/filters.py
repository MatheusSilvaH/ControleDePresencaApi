import django_filters
from apps.presencas.models import Presenca


class PresencaFilter(django_filters.FilterSet):
    pass

    class Meta:
        model = Presenca
        fields = ["id_usuario", "id_sala", "data_criacao", "status"]
