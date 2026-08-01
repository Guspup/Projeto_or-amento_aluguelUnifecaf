import unittest
from src.orcamento_aluguel.imoveis.apartamento import Apartamento
from src.orcamento_aluguel.imoveis.casa import Casa
from src.orcamento_aluguel.imoveis.estudio import Estudio
from src.orcamento_aluguel.contrato import Contrato

class TestNovoCenario(unittest.TestCase):

    def test_apartamento_com_desconto(self):
        # Base 700 + 1 quarto (0) + garagem (300) = 1000
        # 1000 - 5% (50) = 950
        apto = Apartamento(quartos=1, vagas_garagem=1, possui_criancas=False)
        self.assertEqual(apto.calcular_aluguel(), 950.0)

    def test_casa_sem_garagem(self):
        # Base 900 + 2 quartos (250) = 1150
        casa = Casa(quartos=2, vagas_garagem=0)
        self.assertEqual(casa.calcular_aluguel(), 1150.0)

    def test_estudio_vagas_adicionais(self):
        # Base 1200 + 2 vagas (250) + 1 vaga extra (60) = 1510
        estudio = Estudio(vagas_estacionamento=3)
        self.assertEqual(estudio.calcular_aluguel(), 1510.0)

    def test_contrato_parcelamento(self):
        # 2000 / 4 = 500
        contrato = Contrato(numero_parcelas=4)
        self.assertEqual(contrato.valor_parcela, 500.0)

if __name__ == '__main__':
    unittest.main()
