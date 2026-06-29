from apps.core.base_repository import BaseRepository
from apps.core.enums import StatusSalaEnum
from apps.salas.models import SalaAula


class SalaAulaRepository(BaseRepository):
    model = SalaAula

    @classmethod
    def get_aberta_por_leitor(cls, id_leitor):
        return cls.model.objects.filter(
            id_leitor_id=id_leitor, status=StatusSalaEnum.ABERTA
        ).first()
