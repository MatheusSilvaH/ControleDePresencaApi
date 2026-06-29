class BaseService:
    """Camada de serviço genérica delegando à camada de repositório."""

    repository = None

    @classmethod
    def listar_todos(cls):
        return cls.repository.get_all()

    @classmethod
    def listar_com_filtro(cls, filtros: dict):
        return cls.repository.filter_by(filtros)

    @classmethod
    def obter_por_id(cls, pk):
        return cls.repository.get_by_id(pk)

    @classmethod
    def inserir(cls, dados: dict):
        return cls.repository.create(dados)

    @classmethod
    def deletar(cls, pk):
        return cls.repository.delete(pk)
