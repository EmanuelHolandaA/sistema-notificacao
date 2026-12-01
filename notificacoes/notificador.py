"""Contexto do padrão Strategy."""
from .estrategias import EstrategiaEnvio
from .modelos import Notificacao, RegistroEnvio, ResultadoEnvio


class Notificador:
    """Contexto: usa uma EstrategiaEnvio sem conhecer o canal concreto."""

    def __init__(self, estrategia: EstrategiaEnvio):
        self._estrategia = estrategia
        self.historico: list[RegistroEnvio] = []

    def definir_estrategia(self, estrategia: EstrategiaEnvio) -> None:
        """Troca o canal de envio em tempo de execução."""
        self._estrategia = estrategia

    def notificar(self, notificacao: Notificacao) -> ResultadoEnvio:
        try:
            resultado = self._estrategia.enviar(notificacao)
        except ValueError as erro:
            resultado = ResultadoEnvio(False, self._estrategia.nome, str(erro))
        self.historico.append(RegistroEnvio(notificacao, resultado))
        return resultado
