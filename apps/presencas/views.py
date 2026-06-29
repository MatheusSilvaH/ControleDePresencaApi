from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes

from apps.presencas.models import Presenca
from apps.presencas.serializers import PresencaSerializer
from apps.presencas.filters import PresencaFilter
from apps.presencas.services.presenca_service import PresencaService


@extend_schema(tags=["presencas"])
class PresencaViewSet(viewsets.ViewSet):
    """Controller REST: listar todos, listar com filtro, inserir e deletar."""

    pagination_class = PageNumberPagination

    @extend_schema(
        summary="Listar todos / filtrar por campos",
        parameters=[
            OpenApiParameter("id_usuario", str, OpenApiParameter.QUERY, description="Filtra por id do usuário"),
            OpenApiParameter("id_sala", str, OpenApiParameter.QUERY, description="Filtra por id da sala"),
            OpenApiParameter("data_criacao", str, OpenApiParameter.QUERY, description="Filtra por data de criação"),
            OpenApiParameter("status", str, OpenApiParameter.QUERY, description="Filtra por status (0=Pendente, 1=Valido, 2=Invalido)"),
        ],
        responses=PresencaSerializer(many=True),
    )
    def list(self, request):
        # Listar todos + listar com filtro (filtros = campos da tabela)
        queryset = PresencaService.listar_todos()
        queryset = PresencaFilter(request.query_params, queryset=queryset).qs

        paginator = self.pagination_class()
        page = paginator.paginate_queryset(queryset, request, view=self)
        serializer = PresencaSerializer(page, many=True)
        return paginator.get_paginated_response(serializer.data)

    @extend_schema(
        summary="Obter por id",
        parameters=[
            OpenApiParameter("id", OpenApiTypes.INT, OpenApiParameter.PATH),
        ],
        responses=PresencaSerializer,
    )
    def retrieve(self, request, pk=None):
        instancia = PresencaService.obter_por_id(pk)
        if instancia is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
        return Response(PresencaSerializer(instancia).data)

    @extend_schema(
        summary="Inserir",
        request=PresencaSerializer,
        responses={201: PresencaSerializer},
    )
    def create(self, request):
        serializer = PresencaSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instancia = PresencaService.inserir(serializer.validated_data)
        return Response(
            PresencaSerializer(instancia).data, status=status.HTTP_201_CREATED
        )

    @extend_schema(
        summary="Deletar",
        parameters=[
            OpenApiParameter("id", OpenApiTypes.INT, OpenApiParameter.PATH),
        ],
        responses={204: None, 404: None},
    )
    def destroy(self, request, pk=None):
        deletado = PresencaService.deletar(pk)
        if not deletado:
            return Response(status=status.HTTP_404_NOT_FOUND)
        return Response(status=status.HTTP_204_NO_CONTENT)
