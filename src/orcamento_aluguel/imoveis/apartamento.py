from .imovel import Imovel
from typing import Dict, Any

class Apartamento(Imovel):
    """Representação de um apartamento com regras específicas de cálculo."""

    VALOR_BASE = 700.0
    ACRESCIMO_QUARTO = 200.0
    ACRESCIMO_GARAGEM = 300.0
    DESCONTO_SEM_CRIANCAS = 0.05

    def __init__(self, quartos: int, vagas_garagem: int, possui_criancas: bool) -> None:
        """
        Inicializa um apartamento.

        Args:
            quartos: Quantidade de quartos (1 ou 2).
            vagas_garagem: Quantidade de vagas de garagem (0 ou 1).
            possui_criancas: Se o cliente possui crianças.
        """
        super().__init__(quartos, vagas_garagem)
        self._possui_criancas = possui_criancas

    @property
    def tipo(self) -> str:
        """Retorna o tipo do imóvel."""
        return "Apartamento"

    def calcular_aluguel(self) -> float:
        """Calcula o aluguel mensal aplicando as regras de negócio."""
        valor = self.VALOR_BASE

        if self.quartos == 2:
            valor += self.ACRESCIMO_QUARTO
        
        if self.vagas_garagem > 0:
            valor += self.ACRESCIMO_GARAGEM

        if not self._possui_criancas:
            valor -= valor * self.DESCONTO_SEM_CRIANCAS

        return round(valor, 2)

    def obter_detalhes_calculo(self) -> Dict[str, Any]:
        """Retorna os componentes do cálculo."""
        return {
            "tipo": self.tipo,
            "valor_base": self.VALOR_BASE,
            "quartos": self.quartos,
            "vagas": self.vagas_garagem,
            "possui_criancas": self._possui_criancas,
            "valor_final": self.calcular_aluguel()
        }
