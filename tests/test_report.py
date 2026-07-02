from datetime import date
from pathlib import Path

from src.models import Lancamento, ResultadoConciliacao
from src.report import PdfReport


def test_pdf_report_gera_arquivo(tmp_path: Path):
    resultado = ResultadoConciliacao(
        conciliados=[Lancamento(date(2026, 6, 1), -1500.00, "Pagamento Fornecedor X")]
    )
    caminho_saida = tmp_path / "relatorio.pdf"

    PdfReport().gerar(resultado, str(caminho_saida))

    assert caminho_saida.exists()
    assert caminho_saida.stat().st_size > 0


def test_pdf_report_funciona_com_resultado_vazio(tmp_path: Path):
    resultado = ResultadoConciliacao()
    caminho_saida = tmp_path / "relatorio_vazio.pdf"

    PdfReport().gerar(resultado, str(caminho_saida))

    assert caminho_saida.exists()