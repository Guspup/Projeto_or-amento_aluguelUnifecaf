import unittest
from src.orcamento_aluguel.imoveis.apartamento import Apartamento
from src.orcamento_aluguel.imoveis.casa import Casa
from src.orcamento_aluguel.imoveis.estudio import Estudio
from src.orcamento_aluguel.contrato import Contrato

class TestImoveis(unittest.TestCase):
    def test_apartamento_calculo(self):
        # 1 quarto, sem vaga, com criancas
        ap = Apartamento(1, 0, True)
        self.assertEqual(ap.calcular_aluguel(), 700.0)
        # 2 quartos, com vaga, sem criancas
        ap2 = Apartamento(2, 1, False)
        # 700+200+300 = 1200 - 5% = 1140
        self.assertEqual(ap2.calcular_aluguel(), 1140.0)

    def test_casa_calculo(self):
        casa = Casa(2, 1)
        # 900+250+300 = 1450
        self.assertEqual(casa.calcular_aluguel(), 1450.0)

    def test_estudio_calculo(self):
        est = Estudio(3)
        # 1200 + 250 (2 vagas) + 60 (1 vaga extra) = 1510
        self.assertEqual(est.calcular_aluguel(), 1510.0)

class TestContrato(unittest.TestCase):
    def test_parcelamento(self):
        c = Contrato(4)
        self.assertEqual(c.valor_parcela, 500.0)
        with self.assertRaises(ValueError):
            Contrato(6)

if __name__ == '__main__':
    unittest.main()
