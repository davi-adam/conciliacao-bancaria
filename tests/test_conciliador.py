from datetime import date

from src.models import Lancamento
from src.services import Conciliador


def test_lancamentos_iguais_sao_conciliados():
    extrato = [Lancamento(date(2026, 6, 1), -1500.00, "Pagamento Fornecedor X")]
    livro = [Lancamento(date(2026, 6, 1), -1500.00, "Pagamento Fornecedor X")]

    resultado = Conciliador().conciliar(extrato, livro)

    assert len(resultado.conciliados) == 1
    assert len(resultado.apenas_extrato) == 0
    assert len(resultado.apenas_livro) == 0
    assert len(resultado.divergentes) == 0


def test_lancamento_so_no_extrato():
    extrato = [Lancamento(date(2026, 6, 1), -45.90, "Tarifa Bancaria")]
    livro = []

    resultado = Conciliador().conciliar(extrato, livro)

    assert len(resultado.apenas_extrato) == 1
    assert resultado.apenas_extrato[0].descricao == "Tarifa Bancaria"


def test_lancamento_so_no_livro():
    extrato = []
    livro = [Lancamento(date(2026, 6, 7), -600.00, "Pagamento Fornecedor W")]

    resultado = Conciliador().conciliar(extrato, livro)

    assert len(resultado.apenas_livro) == 1
    assert resultado.apenas_livro[0].descricao == "Pagamento Fornecedor W"


def test_lancamento_com_valor_divergente():
    extrato = [Lancamento(date(2026, 6, 5), -320.75, "Pagamento Boleto Luz")]
    livro = [Lancamento(date(2026, 6, 5), -320.00, "Pagamento Boleto Luz")]

    resultado = Conciliador().conciliar(extrato, livro)

    assert len(resultado.divergentes) == 1
    divergencia = resultado.divergentes[0]
    assert divergencia.lancamento_extrato.valor == -320.75
    assert divergencia.lancamento_livro.valor == -320.00