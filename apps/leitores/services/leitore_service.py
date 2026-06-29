from apps.core.base_service import BaseService
from apps.leitores.repositories.leitore_repository import LeitorPresencaRepository


class LeitorPresencaService(BaseService):
    repository = LeitorPresencaRepository
