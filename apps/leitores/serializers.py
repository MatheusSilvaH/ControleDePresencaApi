from rest_framework import serializers
from apps.leitores.models import LeitorPresenca


class LeitorPresencaSerializer(serializers.ModelSerializer):
    class Meta:
        model = LeitorPresenca
        fields = ["id", "codigo_leitor"]
