from django.db import transaction
from django.utils import timezone

from apps.core.base_service import BaseService
from apps.core.enums import StatusSalaEnum, StatusPresencaEnum
from apps.salas.repositories.sala_repository import SalaAulaRepository
from apps.leitores.repositories.leitore_repository import LeitorPresencaRepository
from apps.usuarios.repositories.usuario_repository import UsuarioRepository
from apps.presencas.repositories.presenca_repository import PresencaRepository
from apps.presencas.models import Presenca

# Limiar (em minutos) para validar uma presença pendente.
MINUTOS_VALIDACAO = 25


class SalaAulaService(BaseService):
    repository = SalaAulaRepository

    @classmethod
    @transaction.atomic
    def registrar_leitura(cls, uid: str, codigo_leitor: str) -> bool:
        """
        Processa uma leitura NFC vinda do leitor de presença.

        Regras (resumo):
        - Leitor inexistente -> False
        - Sem sala aberta para o leitor:
            * usuário (uid) é professor -> abre nova sala (True)
            * caso contrário -> False
        - Com sala aberta para o leitor:
            * professor diferente do dono da sala -> False
            * professor dono da sala -> fecha a sala (True)
            * usuário comum:
                - sem presença -> cria presença Pendente (True)
                - presença existente -> valida pelo tempo decorrido (True)
        """
        # 1) O código do leitor precisa existir no banco.
        leitor = LeitorPresencaRepository.get_by_codigo(codigo_leitor)
        if leitor is None:
            return False

        agora = timezone.now()

        # 2) Existe alguma sala ABERTA para esse leitor?
        sala_aberta = SalaAulaRepository.get_aberta_por_leitor(leitor.id)

        # 3) Recupera o usuário pelo UID NFC.
        usuario = UsuarioRepository.get_by_uid_nfc(uid)
        if usuario is None:
            return False

        # ---------------------------------------------------------------
        # CASO A: NÃO há sala aberta para esse leitor.
        # ---------------------------------------------------------------
        if sala_aberta is None:
            # Só um professor pode abrir uma nova sala.
            if not usuario.professor:
                return False

            cls.repository.create({
                "id_usuario_id": usuario.id,
                "id_leitor_id": leitor.id,
                "status": StatusSalaEnum.ABERTA,
                # data_criacao é preenchida automaticamente (auto_now_add)
            })
            return True

        # ---------------------------------------------------------------
        # CASO B: HÁ uma sala aberta para esse leitor.
        # ---------------------------------------------------------------

        # B.1) Usuário é professor.
        if usuario.professor:
            # Professor diferente do que abriu a sala não pode encerrá-la.
            if usuario.id != sala_aberta.id_usuario_id:
                return False

            # Professor dono da sala: encerra a sala.
            sala_aberta.status = StatusSalaEnum.FECHADA
            sala_aberta.data_encerramento = agora
            sala_aberta.save(update_fields=["status", "data_encerramento"])
            return True

        # B.2) Usuário comum (aluno): registra/valida presença.
        presenca = PresencaRepository.get_by_usuario_e_sala(
            usuario.id, sala_aberta.id
        )

        # Sem presença ainda: cria uma Pendente.
        if presenca is None:
            Presenca.objects.create(
                id_usuario_id=usuario.id,
                id_sala_id=sala_aberta.id,
                status=StatusPresencaEnum.PENDENTE,
                # data_criacao automática (auto_now_add)
            )
            return True

        # Já existe presença: valida pelo tempo decorrido desde a criação.
        minutos_decorridos = (agora - presenca.data_criacao).total_seconds() / 60
        if minutos_decorridos >= MINUTOS_VALIDACAO:
            presenca.status = StatusPresencaEnum.VALIDO
        else:
            presenca.status = StatusPresencaEnum.INVALIDO
        presenca.save(update_fields=["status"])
        return True
