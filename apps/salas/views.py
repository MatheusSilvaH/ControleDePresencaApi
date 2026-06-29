from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.pagination import PageNumberPagination
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes

from apps.salas.models import SalaAula
from apps.salas.serializers import (
    SalaAulaSerializer,
    LeituraPresencaRequestSerializer,
    LeituraPresencaResponseSerializer,
)
from apps.salas.filters import SalaAulaFilter
from apps.salas.services.sala_service import SalaAulaService


@extend_schema(tags=["salas"])
class SalaAulaViewSet(viewsets.ViewSet):
    """Controller REST: listar todos, listar com filtro, inserir e deletar."""

    pagination_class = PageNumberPagination

    @extend_schema(
        summary="Listar todos / filtrar por campos",
        parameters=[
            OpenApiParameter("id_usuario", str, OpenApiParameter.QUERY, description="Filtra por id do usuário"),
            OpenApiParameter("id_leitor", str, OpenApiParameter.QUERY, description="Filtra por id do leitor"),
            OpenApiParameter("data_criacao", str, OpenApiParameter.QUERY, description="Filtra por data de criação"),
            OpenApiParameter("data_encerramento", str, OpenApiParameter.QUERY, description="Filtra por data de encerramento"),
            OpenApiParameter("status", str, OpenApiParameter.QUERY, description="Filtra por status (1=Aberta, 2=Fechada)"),
        ],
        responses=SalaAulaSerializer(many=True),
    )
    def list(self, request):
        # Listar todos + listar com filtro (filtros = campos da tabela)
        queryset = SalaAulaService.listar_todos()
        queryset = SalaAulaFilter(request.query_params, queryset=queryset).qs

        paginator = self.pagination_class()
        page = paginator.paginate_queryset(queryset, request, view=self)
        serializer = SalaAulaSerializer(page, many=True)
        return paginator.get_paginated_response(serializer.data)

    @extend_schema(
        summary="Obter por id",
        parameters=[
            OpenApiParameter("id", OpenApiTypes.INT, OpenApiParameter.PATH),
        ],
        responses=SalaAulaSerializer,
    )
    def retrieve(self, request, pk=None):
        instancia = SalaAulaService.obter_por_id(pk)
        if instancia is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
        return Response(SalaAulaSerializer(instancia).data)

    @extend_schema(
        summary="Inserir",
        request=SalaAulaSerializer,
        responses={201: SalaAulaSerializer},
    )
    def create(self, request):
        serializer = SalaAulaSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instancia = SalaAulaService.inserir(serializer.validated_data)
        return Response(
            SalaAulaSerializer(instancia).data, status=status.HTTP_201_CREATED
        )

    @extend_schema(
        summary="Registrar leitura de presença (NFC)",
        description=(
            "Recebe a leitura de um leitor NFC com `uid` e `codigo_leitor` e "
            "aplica as regras de abertura/fechamento de sala e registro/"
            "validação de presença. Retorna `{\"resultado\": true|false}`."
        ),
        request=LeituraPresencaRequestSerializer,
        responses={200: LeituraPresencaResponseSerializer},
    )
    @action(detail=False, methods=["post"], url_path="registrar-leitura")
    def registrar_leitura(self, request):
        serializer = LeituraPresencaRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        resultado = SalaAulaService.registrar_leitura(
            uid=serializer.validated_data["uid"],
            codigo_leitor=serializer.validated_data["codigo_leitor"],
        )
        return Response({"resultado": resultado}, status=status.HTTP_200_OK)

    @extend_schema(
        summary="Deletar",
        parameters=[
            OpenApiParameter("id", OpenApiTypes.INT, OpenApiParameter.PATH),
        ],
        responses={204: None, 404: None},
    )
    def destroy(self, request, pk=None):
        deletado = SalaAulaService.deletar(pk)
        if not deletado:
            return Response(status=status.HTTP_404_NOT_FOUND)
        return Response(status=status.HTTP_204_NO_CONTENT)
