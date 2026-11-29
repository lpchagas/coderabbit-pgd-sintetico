import unittest

from saudacao import saudacao


class SaudacaoTest(unittest.TestCase):
    def test_saudacao_padrao(self):
        self.assertEqual(saudacao(), "Ola, visitante!")


if __name__ == "__main__":
    unittest.main()
