from apps.core.base_repository import BaseRepository
from apps.usuarios.models import Usuario


class UsuarioRepository(BaseRepository):
    model = Usuario

    @classmethod
    def get_by_uid_nfc(cls, uid_nfc: str):
        return cls.model.objects.filter(uid_nfc=uid_nfc).first()

    @classmethod
    def get_by_email(cls, email: str):
        return cls.model.objects.filter(email__iexact=email).first()
