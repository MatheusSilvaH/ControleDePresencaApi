from django.contrib.auth.hashers import make_password, check_password

from apps.core.base_service import BaseService
from apps.usuarios.repositories.usuario_repository import UsuarioRepository


class UsuarioService(BaseService):
    repository = UsuarioRepository

    @classmethod
    def inserir(cls, dados: dict):
        # Aplica hash na senha antes de persistir (nunca salvar em texto puro).
        if "senha" in dados and dados["senha"]:
            dados = dict(dados)
            dados["senha"] = make_password(dados["senha"])
        return cls.repository.create(dados)

    @classmethod
    def autenticar(cls, email: str, senha: str):
        """
        Valida e-mail + senha. Retorna a instância de Usuario se as credenciais
        forem válidas, ou None caso contrário.
        """
        usuario = cls.repository.get_by_email(email)
        if usuario is None:
            return None
        if not check_password(senha, usuario.senha):
            return None
        return usuario
