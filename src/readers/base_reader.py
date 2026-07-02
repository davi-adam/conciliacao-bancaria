from abc import ABC, abstractmethod
from pathlib import Path
from typing import List

from src.models import Lancamento

class LancamentoReader(ABC):
    def ler(self, caminho_arquivo: str) -> List[Lancamento]:
        caminho = Path(caminho_arquivo)

        if not caminho.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {caminho_arquivo}")
        return self._processar(caminho)
    
    @abstractmethod
    def _processar(self, caminho: Path) -> List[Lancamento]:
        raise NotImplementedError