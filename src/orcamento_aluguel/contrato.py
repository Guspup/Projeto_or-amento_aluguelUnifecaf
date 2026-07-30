class Contrato:
    """Gerencia o parcelamento do contrato imobiliário."""

    VALOR_TOTAL_CONTRATO = 2000.0
    MAX_PARCELAS = 5

    def __init__(self, numero_parcelas: int) -> None:
        """
        Inicializa o contrato.

        Args:
            numero_parcelas: Número de parcelas (entre 1 e 5).

        Raises:
            ValueError: Se o número de parcelas for inválido.
        """
        if not (1 <= numero_parcelas <= self.MAX_PARCELAS):
            raise ValueError(f"O número de parcelas deve estar entre 1 e {self.MAX_PARCELAS}.")
        
        self._numero_parcelas = numero_parcelas

    @property
    def valor_parcela(self) -> float:
        """Calcula e retorna o valor de cada parcela."""
        return round(self.VALOR_TOTAL_CONTRATO / self._numero_parcelas, 2)

    @property
    def numero_parcelas(self) -> int:
        """Retorna o número de parcelas."""
        return self._numero_parcelas
