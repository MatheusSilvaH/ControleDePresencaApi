from apps.core.base_service import BaseService
from apps.presencas.repositories.presenca_repository import PresencaRepository


class PresencaService(BaseService):
    repository = PresencaRepository
