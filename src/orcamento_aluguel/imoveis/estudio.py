from .imovel import Imovel
from typing import Dict, Any

class Estudio(Imovel):
    """Representação de um estúdio com regras específicas de cálculo."""

    VALOR_BASE = 1200.0
    CUSTO_DUAS_VAGAS = 250.0
    CUSTO_VAGA_ADICIONAL = 60.0

    def __init__(self, vagas_estacionamento: int) -> None:
        """
        Inicializa um estúdio.

        Args:
            vagas_estacionamento: Quantidade de vagas de estacionamento (0 ou mais).
        """
        # Estúdio não varia por quarto, fixo em 1 quarto internamente para satisfazer a interface Imovel
        super().__init__(quartos=1, vagas_garagem=0)
        self._vagas_estacionamento = vagas_estacionamento

    @property
    def tipo(self) -> str:
        """Retorna o tipo do imóvel."""
        return "Estudio"

    @property
    def vagas_estacionamento(self) -> int:
        """Retorna a quantidade de vagas de estacionamento."""
        return self._vagas_estacionamento

    def calcular_aluguel(self) -> float:
        """Calcula o aluguel mensal aplicando as regras de estacionamento."""
        valor = self.VALOR_BASE

        if self._vagas_estacionamento >= 2:
            valor += self.CUSTO_DUAS_VAGAS
            if self._vagas_estacionamento > 2:
                vagas_extras = self._vagas_estacionamento - 2
                valor += vagas_extras * self.CUSTO_VAGA_ADICIONAL
        
        return round(valor, 2)

    def obter_detalhes_calculo(self) -> Dict[str, Any]:
        """Retorna os componentes do cálculo."""
        return {
            "tipo": self.tipo,
            "valor_base": self.VALOR_BASE,
            "vagas_estacionamento": self._vagas_estacionamento,
            "valor_final": self.calcular_aluguel()
        }
