import csv
import os
from datetime import datetime
from typing import List
from .imoveis.imovel import Imovel
from .contrato import Contrato

class ExportadorCSV:
    """Responsável por gerar o arquivo CSV com a simulação do orçamento."""

    @staticmethod
    def exportar(imovel: Imovel, contrato: Contrato, nome_arquivo: str = None) -> str:
        """
        Gera o arquivo CSV de simulação.

        Args:
            imovel: Instância do imóvel.
            contrato: Instância do contrato.
            nome_arquivo: Nome opcional para o arquivo.

        Returns:
            O caminho do arquivo gerado.
        """
        if not nome_arquivo:
            data_atual = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            nome_arquivo = f"output/orcamento_{data_atual}.csv"
        
        os.makedirs("output", exist_ok=True)

        aluguel = imovel.calcular_aluguel()
        valor_parcela = contrato.valor_parcela
        parcelas_totais = contrato.numero_parcelas

        with open(nome_arquivo, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["mes", "tipo_imovel", "valor_aluguel", "valor_parcela_contrato", "valor_total_mes"])
            
            for mes in range(1, 13):
                parcela_mes = valor_parcela if mes <= parcelas_totais else 0.0
                total_mes = aluguel + parcela_mes
                
                writer.writerow([
                    mes,
                    imovel.tipo,
                    f"{aluguel:.2f}",
                    f"{parcela_mes:.2f}",
                    f"{total_mes:.2f}"
                ])
        
        return nome_arquivo
