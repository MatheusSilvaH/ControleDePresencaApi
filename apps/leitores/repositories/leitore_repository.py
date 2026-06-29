from apps.core.base_repository import BaseRepository
from apps.leitores.models import LeitorPresenca


class LeitorPresencaRepository(BaseRepository):
    model = LeitorPresenca

    @classmethod
    def get_by_codigo(cls, codigo_leitor: str):
        return cls.model.objects.filter(codigo_leitor=codigo_leitor).first()
