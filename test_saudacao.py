import unittest

from saudacao import saudacao, saudacao_personalizada


class SaudacaoTest(unittest.TestCase):
    def test_saudacao_padrao(self):
        self.assertEqual(saudacao(), "Ola, visitante!")

    def test_saudacao_personalizada_remove_espacos_externos(self):
        self.assertEqual(saudacao_personalizada("  pessoa ficticia  "), "Ola, pessoa ficticia!")

    def test_nome_vazio_e_rejeitado(self):
        with self.assertRaises(ValueError):
            saudacao_personalizada("  ")


if __name__ == "__main__":
    unittest.main()
