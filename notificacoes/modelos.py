"""Modelos de dados do sistema de notificação."""
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Notificacao:
    destinatario: str
    assunto: str
    mensagem: str
    criada_em: datetime = field(default_factory=datetime.now)


@dataclass
class ResultadoEnvio:
    sucesso: bool
    canal: str
    detalhe: str


@dataclass
class RegistroEnvio:
    notificacao: Notificacao
    resultado: ResultadoEnvio
