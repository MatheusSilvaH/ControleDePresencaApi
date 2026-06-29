from rest_framework import serializers
from apps.salas.models import SalaAula


class SalaAulaSerializer(serializers.ModelSerializer):
    class Meta:
        model = SalaAula
        fields = ["id", "id_usuario", "id_leitor", "data_criacao", "data_encerramento", "status"]


class LeituraPresencaRequestSerializer(serializers.Serializer):
    """Payload enviado pelo leitor de presença."""
    uid = serializers.CharField(max_length=255)
    codigo_leitor = serializers.CharField(max_length=100)


class LeituraPresencaResponseSerializer(serializers.Serializer):
    """Resposta booleana do processamento da leitura."""
    resultado = serializers.BooleanField()
