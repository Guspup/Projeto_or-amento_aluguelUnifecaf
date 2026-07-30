from .imoveis.apartamento import Apartamento
from .imoveis.casa import Casa
from .imoveis.estudio import Estudio
from .contrato import Contrato
from .exportador_csv import ExportadorCSV

class CLI:
    """Gerencia a interação com o usuário no terminal."""

    def run(self):
        print("=== Orcamento de Aluguel - Imobiliaria R.M ===")
        while True:
            imovel = self._obter_imovel()
            contrato = self._obter_contrato()
            
            aluguel = imovel.calcular_aluguel()
            parcela = contrato.valor_parcela
            
            print("\n--- Resumo do Orçamento ---")
            print(f"Tipo de Imóvel: {imovel.tipo}")
            print(f"Aluguel Mensal: R$ {aluguel:.2f}")
            print(f"Parcela do Contrato ({contrato.numero_parcelas}x): R$ {parcela:.2f}")
            print(f"Total nos meses com contrato: R$ {aluguel + parcela:.2f}")
            
            if self._perguntar_sim_nao("Deseja exportar o CSV com as 12 parcelas?"):
                caminho = ExportadorCSV.exportar(imovel, contrato)
                print(f"Arquivo salvo em: {caminho}")
            
            if not self._perguntar_sim_nao("Deseja fazer nova simulação?"):
                print("Encerrando sistema. Obrigado!")
                break

    def _obter_imovel(self):
        while True:
            print("\nMenu: [1] Apartamento [2] Casa [3] Estúdio")
            opcao = input("Escolha o tipo de imóvel: ")
            
            if opcao == '1':
                quartos = self._obter_int("Quantidade de quartos (1 ou 2): ", [1, 2])
                vagas = self._obter_int("Possui vaga de garagem? (1 para sim, 0 para não): ", [0, 1])
                criancas = self._perguntar_sim_nao("Possui crianças?")
                return Apartamento(quartos, vagas, criancas)
            elif opcao == '2':
                quartos = self._obter_int("Quantidade de quartos (1 ou 2): ", [1, 2])
                vagas = self._obter_int("Possui vaga de garagem? (1 para sim, 0 para não): ", [0, 1])
                return Casa(quartos, vagas)
            elif opcao == '3':
                vagas = self._obter_int_ge("Quantidade de vagas de estacionamento (>= 0): ", 0)
                return Estudio(vagas)
            
            print("Opção inválida. Tente novamente.")

    def _obter_contrato(self):
        parcelas = self._obter_int("Parcelas do contrato (1 a 5): ", [1, 2, 3, 4, 5])
        return Contrato(parcelas)

    def _perguntar_sim_nao(self, mensagem):
        while True:
            resp = input(f"{mensagem} (s/n): ").lower()
            if resp == 's': return True
            if resp == 'n': return False
            print("Resposta inválida. Digite 's' ou 'n'.")

    def _obter_int(self, mensagem, opcoes_validas):
        while True:
            try:
                val = int(input(mensagem))
                if val in opcoes_validas: return val
                print(f"Valor inválido. Escolha entre: {opcoes_validas}")
            except ValueError:
                print("Entrada inválida. Digite um número.")

    def _obter_int_ge(self, mensagem, min_val):
        while True:
            try:
                val = int(input(mensagem))
                if val >= min_val: return val
                print(f"Valor inválido. Deve ser >= {min_val}")
            except ValueError:
                print("Entrada inválida. Digite um número.")
