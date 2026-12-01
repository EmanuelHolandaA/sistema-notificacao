"""Demonstração do padrão Strategy em um sistema de notificação (console)."""
from notificacoes import (
    EmailStrategy,
    Notificacao,
    Notificador,
    PushStrategy,
    SmsStrategy,
)


def mostrar(resultado):
    status = "OK  " if resultado.sucesso else "FALHA"
    print(f"   -> [{status}] {resultado.canal}: {resultado.detalhe}\n")


def main():
    notificador = Notificador(EmailStrategy())

    print("1) Envio por e-mail")
    mostrar(notificador.notificar(Notificacao(
        "emanuel@exemplo.com", "Pedido confirmado",
        "Seu pedido #123 foi confirmado.")))

    print("2) Trocando a estratégia para SMS em tempo de execução")
    notificador.definir_estrategia(SmsStrategy())
    mostrar(notificador.notificar(Notificacao(
        "(88) 99999-1234", "Entrega", "Seu pedido saiu para entrega.")))

    print("3) Trocando a estratégia para Push")
    notificador.definir_estrategia(PushStrategy())
    mostrar(notificador.notificar(Notificacao(
        "token-dispositivo-abc123", "Promoção", "Frete grátis hoje!")))

    print("4) Caso de erro: SMS com telefone inválido")
    notificador.definir_estrategia(SmsStrategy())
    mostrar(notificador.notificar(Notificacao(
        "123", "Teste", "Mensagem curta.")))


if __name__ == "__main__":
    main()
