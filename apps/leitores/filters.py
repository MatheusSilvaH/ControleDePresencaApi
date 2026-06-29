import django_filters
from apps.leitores.models import LeitorPresenca


class LeitorPresencaFilter(django_filters.FilterSet):
    pass

    class Meta:
        model = LeitorPresenca
        fields = ["codigo_leitor"]
