import unittest

from app_vulneravel import criar_banco as criar_banco_vulneravel, autenticar_vulneravel
from app import criar_banco, autenticar


class TesteLoginVulneravel(unittest.TestCase):
    """Evidencia a falha (CWE-89) antes da correcao."""

    def setUp(self):
        self.db = criar_banco_vulneravel()

    def tearDown(self):
        self.db.close()

    def test_login_valido(self):
        self.assertTrue(autenticar_vulneravel(self.db, 'aluna', 'senha-de-teste'))

    def test_payload_sql_injection_burla_autenticacao(self):
        # Prova a falha: autentica sem saber a senha correta.
        payload = "aluna' -- "
        self.assertTrue(autenticar_vulneravel(self.db, payload, 'qualquer-coisa'))


class TesteLoginCorrigido(unittest.TestCase):
    """Confirma que a correcao (parametrizacao) mitiga a falha."""

    def setUp(self):
        self.db = criar_banco()

    def tearDown(self):
        self.db.close()

    def test_login_valido(self):
        self.assertTrue(autenticar(self.db, 'aluna', 'senha-de-teste'))

    def test_login_invalido(self):
        self.assertFalse(autenticar(self.db, 'aluna', 'errada'))

    def test_mesmo_payload_agora_e_tratado_como_dado(self):
        payload = "aluna' -- "
        self.assertFalse(autenticar(self.db, payload, 'qualquer-coisa'))


if __name__ == '__main__':
    unittest.main()
