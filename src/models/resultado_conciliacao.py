from dataclasses import dataclass, field
from typing import List

from src.models.lancamento import Lancamento

@dataclass
class Divergencia:
    lancamento_extrato: Lancamento
    lancamento_livro: Lancamento

@dataclass
class ResultadoConciliacao:
    conciliados: List[Lancamento] = field(default_factory=list)
    apenas_extrato: List[Lancamento] = field(default_factory=list)
    apenas_livro: List[Lancamento] = field(default_factory=list)
    divergentes: List[Divergencia] = field(default_factory=list)