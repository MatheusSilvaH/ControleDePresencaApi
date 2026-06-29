class BaseRepository:
    """Repositório genérico que encapsula o acesso ao ORM."""

    model = None

    @classmethod
    def get_all(cls):
        return cls.model.objects.all()

    @classmethod
    def get_by_id(cls, pk):
        return cls.model.objects.filter(pk=pk).first()

    @classmethod
    def filter_by(cls, filtros: dict):
        filtros_limpos = {k: v for k, v in filtros.items() if v not in (None, "")}
        return cls.model.objects.filter(**filtros_limpos)

    @classmethod
    def create(cls, dados: dict):
        return cls.model.objects.create(**dados)

    @classmethod
    def delete(cls, pk):
        instancia = cls.get_by_id(pk)
        if instancia is None:
            return False
        instancia.delete()
        return True
