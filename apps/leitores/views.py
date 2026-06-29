from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes

from apps.leitores.models import LeitorPresenca
from apps.leitores.serializers import LeitorPresencaSerializer
from apps.leitores.filters import LeitorPresencaFilter
from apps.leitores.services.leitore_service import LeitorPresencaService


@extend_schema(tags=["leitores"])
class LeitorPresencaViewSet(viewsets.ViewSet):
    """Controller REST: listar todos, listar com filtro, inserir e deletar."""

    pagination_class = PageNumberPagination

    @extend_schema(
        summary="Listar todos / filtrar por campos",
        parameters=[
            OpenApiParameter("codigo_leitor", str, OpenApiParameter.QUERY, description="Filtra por código do leitor"),
        ],
        responses=LeitorPresencaSerializer(many=True),
    )
    def list(self, request):
        # Listar todos + listar com filtro (filtros = campos da tabela)
        queryset = LeitorPresencaService.listar_todos()
        queryset = LeitorPresencaFilter(request.query_params, queryset=queryset).qs

        paginator = self.pagination_class()
        page = paginator.paginate_queryset(queryset, request, view=self)
        serializer = LeitorPresencaSerializer(page, many=True)
        return paginator.get_paginated_response(serializer.data)

    @extend_schema(
        summary="Obter por id",
        parameters=[
            OpenApiParameter("id", OpenApiTypes.INT, OpenApiParameter.PATH),
        ],
        responses=LeitorPresencaSerializer,
    )
    def retrieve(self, request, pk=None):
        instancia = LeitorPresencaService.obter_por_id(pk)
        if instancia is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
        return Response(LeitorPresencaSerializer(instancia).data)

    @extend_schema(
        summary="Inserir",
        request=LeitorPresencaSerializer,
        responses={201: LeitorPresencaSerializer},
    )
    def create(self, request):
        serializer = LeitorPresencaSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instancia = LeitorPresencaService.inserir(serializer.validated_data)
        return Response(
            LeitorPresencaSerializer(instancia).data, status=status.HTTP_201_CREATED
        )

    @extend_schema(
        summary="Deletar",
        parameters=[
            OpenApiParameter("id", OpenApiTypes.INT, OpenApiParameter.PATH),
        ],
        responses={204: None, 404: None},
    )
    def destroy(self, request, pk=None):
        deletado = LeitorPresencaService.deletar(pk)
        if not deletado:
            return Response(status=status.HTTP_404_NOT_FOUND)
        return Response(status=status.HTTP_204_NO_CONTENT)
