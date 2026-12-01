"""Padrão STRATEGY: cada canal de envio é uma estratégia intercambiável.

A interface EstrategiaEnvio define o contrato. Cada canal concreto
(E-mail, SMS, Push) implementa as suas próprias regras de validação e de
envio, sem que o resto do sistema precise conhecer esses detalhes.
"""
from abc import ABC, abstractmethod

from .modelos import Notificacao, ResultadoEnvio


class EstrategiaEnvio(ABC):
    """Interface comum a todos os canais de envio."""

    @property
    @abstractmethod
    def nome(self) -> str:
        ...

    @abstractmethod
    def enviar(self, notificacao: Notificacao) -> ResultadoEnvio:
        ...


class EmailStrategy(EstrategiaEnvio):
    @property
    def nome(self) -> str:
        return "E-mail"

    def enviar(self, notificacao: Notificacao) -> ResultadoEnvio:
        if "@" not in notificacao.destinatario:
            raise ValueError("Endereço de e-mail inválido.")
        print(f"[E-MAIL] Para: {notificacao.destinatario} | "
              f"Assunto: {notificacao.assunto} | {notificacao.mensagem}")
        return ResultadoEnvio(True, self.nome, "E-mail enviado com sucesso.")


class SmsStrategy(EstrategiaEnvio):
    LIMITE_CARACTERES = 160

    @property
    def nome(self) -> str:
        return "SMS"

    def enviar(self, notificacao: Notificacao) -> ResultadoEnvio:
        telefone = "".join(c for c in notificacao.destinatario if c.isdigit())
        if len(telefone) < 10:
            raise ValueError("Número de telefone inválido.")
        if len(notificacao.mensagem) > self.LIMITE_CARACTERES:
            raise ValueError(
                f"SMS excede {self.LIMITE_CARACTERES} caracteres.")
        print(f"[SMS] Para: {telefone} | {notificacao.mensagem}")
        return ResultadoEnvio(True, self.nome, "SMS enviado com sucesso.")


class PushStrategy(EstrategiaEnvio):
    @property
    def nome(self) -> str:
        return "Push"

    def enviar(self, notificacao: Notificacao) -> ResultadoEnvio:
        if not notificacao.destinatario.strip():
            raise ValueError("Token do dispositivo ausente.")
        print(f"[PUSH] Dispositivo: {notificacao.destinatario} | "
              f"{notificacao.assunto}: {notificacao.mensagem}")
        return ResultadoEnvio(True, self.nome, "Push enviado com sucesso.")
