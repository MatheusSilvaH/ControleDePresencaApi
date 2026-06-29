from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.pagination import PageNumberPagination
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes

from apps.usuarios.models import Usuario
from apps.usuarios.serializers import UsuarioSerializer, LoginRequestSerializer
from apps.usuarios.filters import UsuarioFilter
from apps.usuarios.services.usuario_service import UsuarioService


@extend_schema(tags=["usuarios"])
class UsuarioViewSet(viewsets.ViewSet):
    """Controller REST: listar todos, listar com filtro, inserir e deletar."""

    pagination_class = PageNumberPagination

    @extend_schema(
        summary="Listar todos / filtrar por campos",
        parameters=[
            OpenApiParameter("nome", str, OpenApiParameter.QUERY, description="Filtra por nome (busca parcial)"),
            OpenApiParameter("email", str, OpenApiParameter.QUERY, description="Filtra por email"),
            OpenApiParameter("matricula", str, OpenApiParameter.QUERY, description="Filtra por matrícula"),
            OpenApiParameter("uid_nfc", str, OpenApiParameter.QUERY, description="Filtra por UID NFC"),
            OpenApiParameter("professor", str, OpenApiParameter.QUERY, description="Filtra por professor (true/false)"),
        ],
        responses=UsuarioSerializer(many=True),
    )
    def list(self, request):
        # Listar todos + listar com filtro (filtros = campos da tabela)
        queryset = UsuarioService.listar_todos()
        queryset = UsuarioFilter(request.query_params, queryset=queryset).qs

        paginator = self.pagination_class()
        page = paginator.paginate_queryset(queryset, request, view=self)
        serializer = UsuarioSerializer(page, many=True)
        return paginator.get_paginated_response(serializer.data)

    @extend_schema(
        summary="Obter por id",
        parameters=[
            OpenApiParameter("id", OpenApiTypes.INT, OpenApiParameter.PATH),
        ],
        responses=UsuarioSerializer,
    )
    def retrieve(self, request, pk=None):
        instancia = UsuarioService.obter_por_id(pk)
        if instancia is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
        return Response(UsuarioSerializer(instancia).data)

    @extend_schema(
        summary="Inserir",
        request=UsuarioSerializer,
        responses={201: UsuarioSerializer},
    )
    def create(self, request):
        serializer = UsuarioSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instancia = UsuarioService.inserir(serializer.validated_data)
        return Response(
            UsuarioSerializer(instancia).data, status=status.HTTP_201_CREATED
        )

    @extend_schema(
        summary="Login (autenticação por email e senha)",
        description=(
            "Valida email e senha. Em caso de sucesso retorna os dados do "
            "usuário (sem a senha). Em caso de falha retorna 401."
        ),
        request=LoginRequestSerializer,
        responses={200: UsuarioSerializer, 401: None},
    )
    @action(detail=False, methods=["post"], url_path="login")
    def login(self, request):
        serializer = LoginRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        usuario = UsuarioService.autenticar(
            email=serializer.validated_data["email"],
            senha=serializer.validated_data["senha"],
        )
        if usuario is None:
            return Response(
                {"detail": "E-mail ou senha inválidos."},
                status=status.HTTP_401_UNAUTHORIZED,
            )
        return Response(UsuarioSerializer(usuario).data, status=status.HTTP_200_OK)

    @extend_schema(
        summary="Deletar",
        parameters=[
            OpenApiParameter("id", OpenApiTypes.INT, OpenApiParameter.PATH),
        ],
        responses={204: None, 404: None},
    )
    def destroy(self, request, pk=None):
        deletado = UsuarioService.deletar(pk)
        if not deletado:
            return Response(status=status.HTTP_404_NOT_FOUND)
        return Response(status=status.HTTP_204_NO_CONTENT)
