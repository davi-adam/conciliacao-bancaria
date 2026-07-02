from abc import ABC, abstractmethod

from src.models import ResultadoConciliacao

class Report(ABC):
    @abstractmethod
    def gerar(self, resultado: ResultadoConciliacao, caminho_saida: str) -> None:
        raise NotImplementedError