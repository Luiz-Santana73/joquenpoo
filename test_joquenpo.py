import unittest

from interface import jogar
from joquenpo import decidir_vencedor, ganhar, perder


class TestDecidirVencedor(unittest.TestCase):
    def test_empates(self):
        for jogada in (1, 2, 3):
            self.assertEqual(decidir_vencedor(jogada, jogada), "empate")

    def test_vitorias_do_jogador(self):
        # pedra vence tesoura, papel vence pedra, tesoura vence papel
        self.assertEqual(decidir_vencedor(1, 3), "you")
        self.assertEqual(decidir_vencedor(2, 1), "you")
        self.assertEqual(decidir_vencedor(3, 2), "you")

    def test_vitorias_do_pc(self):
        self.assertEqual(decidir_vencedor(3, 1), "pc")
        self.assertEqual(decidir_vencedor(1, 2), "pc")
        self.assertEqual(decidir_vencedor(2, 3), "pc")

    def test_frases_separadas(self):
        # regressão: frases sem vírgula se colavam numa só
        self.assertEqual(len(ganhar), 7)
        self.assertEqual(len(perder), 7)


if __name__ == "__main__":
    unittest.main()


class TestJogar(unittest.TestCase):
    def test_rodada_da_janela(self):
        resultado = jogar(1, escolha_pc=3)  # pedra vence tesoura
        self.assertEqual(resultado["vencedor"], "you")
        self.assertIn(resultado["frase"], [f.replace("\033[m", "") for f in ganhar])
        self.assertNotIn("\033", jogar(1, escolha_pc=2)["frase"])
