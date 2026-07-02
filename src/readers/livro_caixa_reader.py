from pathlib import Path
from typing import List

import pandas as pd

from src.models import Lancamento
from src.readers.base_reader import LancamentoReader

class LivroCaixaReader(LancamentoReader):
    COLUNAS_ESPERADAS = {"data_lancamento", "descricao", "valor"}

    def _processar(self, caminho: Path) -> List[Lancamento]:
        df = pd.read_csv(caminho)
        df.columns = [coluna.strip().lower() for coluna in df.columns]

        colunas_faltando = self.COLUNAS_ESPERADAS - set(df.columns)
        if colunas_faltando:
            raise ValueError(f"Colunas faltando no livro-caixa: {colunas_faltando}")
        
        lancamentos = []
        for _, linha in df.iterrows():
            lancamento = Lancamento(
                data=pd.to_datetime(linha["data_lancamento"]).date(),
                valor=float(linha["valor"]),
                descricao=str(linha["descricao"]).strip()
            )
            lancamentos.append(lancamento)

        return lancamentos