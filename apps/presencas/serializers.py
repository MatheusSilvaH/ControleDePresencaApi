from rest_framework import serializers
from apps.presencas.models import Presenca


class PresencaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Presenca
        fields = ["id", "id_usuario", "id_sala", "data_criacao", "status"]
