import unittest

from notificacoes import (
    EmailStrategy, Notificacao, Notificador, PushStrategy, SmsStrategy,
)


class TestStrategy(unittest.TestCase):
    def test_email_valido(self):
        n = Notificador(EmailStrategy())
        r = n.notificar(Notificacao("a@b.com", "x", "y"))
        self.assertTrue(r.sucesso)
        self.assertEqual(r.canal, "E-mail")

    def test_email_invalido(self):
        r = Notificador(EmailStrategy()).notificar(
            Notificacao("sem-arroba", "x", "y"))
        self.assertFalse(r.sucesso)

    def test_sms_limite(self):
        r = Notificador(SmsStrategy()).notificar(
            Notificacao("88999991234", "x", "a" * 161))
        self.assertFalse(r.sucesso)

    def test_troca_de_estrategia_em_runtime(self):
        n = Notificador(EmailStrategy())
        n.definir_estrategia(PushStrategy())
        r = n.notificar(Notificacao("token", "t", "m"))
        self.assertEqual(r.canal, "Push")
        self.assertTrue(r.sucesso)

    def test_historico_registra_envios(self):
        n = Notificador(EmailStrategy())
        n.notificar(Notificacao("a@b.com", "x", "y"))
        n.notificar(Notificacao("invalido", "x", "y"))
        self.assertEqual(len(n.historico), 2)
        self.assertFalse(n.historico[1].resultado.sucesso)


if __name__ == "__main__":
    unittest.main()
