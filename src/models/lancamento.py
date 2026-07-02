from dataclasses import dataclass
from datetime import date

@dataclass(frozen=True)
class Lancamento:
    """Representa um lançamento financeiro (extrato ou livro-caixa)."""

    data: date
    valor: float
    descricao: str

    def __post_init__(self) -> None:
        if not isinstance(self.data, date):
            raise TypeError(f"'data' deve ser do tipo date, recebido: {type(self.data)}")
        
        if not isinstance(self.valor, (int, float)):
            raise TypeError(f"'valor' deve ser numérico, recebido: {type(self.valor)}")
        
        if not self.descricao or not self.descricao.strip():
            raise ValueError("'descricao' não pode ser vazia.")
        
    def chave_comparacao(self) -> tuple:
        return (self.data, round(self.valor, 2))