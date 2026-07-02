from pathlib import Path

import pytest

from src.readers import ExtratoReader, LivroCaixaReader


@pytest.fixture
def arquivo_extrato(tmp_path: Path) -> Path:
    conteudo = (
        "data,historico,valor\n"
        "2026-06-01,Pagamento Fornecedor X,-1500.00\n"
        "2026-06-02,Deposito Cliente Y,3200.50\n"
    )
    caminho = tmp_path / "extrato.csv"
    caminho.write_text(conteudo)
    return caminho


@pytest.fixture
def arquivo_livro_caixa(tmp_path: Path) -> Path:
    conteudo = (
        "data_lancamento,descricao,valor\n"
        "2026-06-01,Pagamento Fornecedor X,-1500.00\n"
    )
    caminho = tmp_path / "livro_caixa.csv"
    caminho.write_text(conteudo)
    return caminho


def test_extrato_reader_le_lancamentos_corretamente(arquivo_extrato):
    lancamentos = ExtratoReader().ler(str(arquivo_extrato))

    assert len(lancamentos) == 2
    assert lancamentos[0].descricao == "Pagamento Fornecedor X"
    assert lancamentos[0].valor == -1500.00


def test_livro_caixa_reader_le_lancamentos_corretamente(arquivo_livro_caixa):
    lancamentos = LivroCaixaReader().ler(str(arquivo_livro_caixa))

    assert len(lancamentos) == 1
    assert lancamentos[0].descricao == "Pagamento Fornecedor X"


def test_extrato_reader_lanca_erro_se_arquivo_nao_existe():
    with pytest.raises(FileNotFoundError):
        ExtratoReader().ler("caminho/que/nao/existe.csv")


def test_extrato_reader_lanca_erro_se_faltar_coluna(tmp_path: Path):
    caminho = tmp_path / "extrato_invalido.csv"
    caminho.write_text("data,valor\n2026-06-01,100.00\n")

    with pytest.raises(ValueError):
        ExtratoReader().ler(str(caminho))