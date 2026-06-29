import django_filters
from apps.usuarios.models import Usuario


class UsuarioFilter(django_filters.FilterSet):
    nome = django_filters.CharFilter(field_name="nome", lookup_expr="icontains")

    class Meta:
        model = Usuario
        fields = ["nome", "email", "matricula", "uid_nfc", "professor"]
