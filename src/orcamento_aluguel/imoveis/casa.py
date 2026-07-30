from .imovel import Imovel
from typing import Dict, Any

class Casa(Imovel):
    """Representação de uma casa com regras específicas de cálculo."""

    VALOR_BASE = 900.0
    ACRESCIMO_QUARTO = 250.0
    ACRESCIMO_GARAGEM = 300.0

    def __init__(self, quartos: int, vagas_garagem: int) -> None:
        """
        Inicializa uma casa.

        Args:
            quartos: Quantidade de quartos (1 ou 2).
            vagas_garagem: Quantidade de vagas de garagem (0 ou mais).
        """
        super().__init__(quartos, vagas_garagem)

    @property
    def tipo(self) -> str:
        """Retorna o tipo do imóvel."""
        return "Casa"

    def calcular_aluguel(self) -> float:
        """Calcula o aluguel mensal aplicando as regras de negócio."""
        valor = self.VALOR_BASE

        if self.quartos == 2:
            valor += self.ACRESCIMO_QUARTO
        
        if self.vagas_garagem > 0:
            valor += self.ACRESCIMO_GARAGEM

        return round(valor, 2)

    def obter_detalhes_calculo(self) -> Dict[str, Any]:
        """Retorna os componentes do cálculo."""
        return {
            "tipo": self.tipo,
            "valor_base": self.VALOR_BASE,
            "quartos": self.quartos,
            "vagas": self.vagas_garagem,
            "valor_final": self.calcular_aluguel()
        }
