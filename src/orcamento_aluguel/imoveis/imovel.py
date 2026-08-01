from abc import ABC, abstractmethod
from typing import Dict, Any

class Imovel(ABC):
    """Classe base abstrata para representação de um imóvel."""

    def __init__(self, quartos: int, vagas_garagem: int) -> None:
        """
        Inicializa um imóvel.

        Args:
            quartos: Quantidade de quartos (geralmente 1 ou 2).
            vagas_garagem: Quantidade de vagas de garagem.
        """
        self._quartos = quartos
        self._vagas_garagem = vagas_garagem

    @property
    def quartos(self) -> int:
        """Retorna a quantidade de quartos."""
        return self._quartos

    @property
    def vagas_garagem(self) -> int:
        """Retorna a quantidade de vagas de garagem."""
        return self._vagas_garagem

    @property
    @abstractmethod
    def tipo(self) -> str:
        """Retorna o tipo descritivo do imóvel."""
        pass

    @abstractmethod
    def calcular_aluguel(self) -> float:
        """
        Calcula o valor mensal do aluguel do imóvel.

        Returns:
            O valor mensal calculado.
        """
        pass

    @abstractmethod
    def obter_detalhes_calculo(self) -> Dict[str, Any]:
        """
        Retorna detalhes analíticos das regras de cálculo aplicadas.

        Returns:
            Dicionário contendo os componentes do cálculo.
        """
        pass
