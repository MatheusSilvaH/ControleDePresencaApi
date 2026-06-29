from apps.core.base_repository import BaseRepository
from apps.presencas.models import Presenca


class PresencaRepository(BaseRepository):
    model = Presenca

    @classmethod
    def get_by_usuario_e_sala(cls, id_usuario, id_sala):
        return cls.model.objects.filter(
            id_usuario_id=id_usuario, id_sala_id=id_sala
        ).first()
