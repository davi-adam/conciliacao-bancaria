from typing import Dict, List, Tuple

from src.models import Divergencia, Lancamento, ResultadoConciliacao

class Conciliador:
    def conciliar(
            self, lancamentos_extrato: List[Lancamento], lancamentos_livro: List[Lancamento]
    ) -> ResultadoConciliacao:
        mapa_livro = self._indexar(lancamentos_livro)
        resultado = ResultadoConciliacao()

        for lancamento_extrato in lancamentos_extrato:
            chave = self._chave_identificacao(lancamento_extrato)
            lancamento_livro = mapa_livro.pop(chave, None)

            if lancamento_livro is None:
                resultado.apenas_extrato.append(lancamento_extrato)
            elif lancamento_extrato.chave_comparacao() == lancamento_livro.chave_comparacao():
                resultado.conciliados.append(lancamento_extrato)
            else:
                resultado.divergentes.append(
                    Divergencia(
                        lancamento_extrato=lancamento_extrato,
                        lancamento_livro=lancamento_livro
                    )
                )
            
        resultado.apenas_livro.extend(mapa_livro.values())

        return resultado
    
    def _indexar(self, lancamentos: List[Lancamento]) -> Dict[Tuple, Lancamento]:
        return {self._chave_identificacao(l): l for l in lancamentos}
    
    def _chave_identificacao(self, lancamento: Lancamento) -> Tuple:
        return (lancamento.data, lancamento.descricao)