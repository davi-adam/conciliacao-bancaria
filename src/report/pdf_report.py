from fpdf import FPDF

from src.models import ResultadoConciliacao
from src.report.base_report import Report

class PdfReport(Report):
    def gerar(self, resultado: ResultadoConciliacao, caminho_saida: str) -> None:
        pdf = FPDF()
        pdf.add_page()

        self._escrever_titulo(pdf)
        self._escrever_resumo(pdf, resultado)
        self._escrever_secao_lancamentos(pdf, "Conciliados", resultado.conciliados)
        self._escrever_secao_lancamentos(pdf, "Somente no Extrato", resultado.apenas_extrato)
        self._escrever_secao_lancamentos(pdf, "Somente no Livro-Caixa", resultado.apenas_livro)
        self._escrever_secao_divergencias(pdf, resultado)

        pdf.output(caminho_saida)

    def _escrever_titulo(self, pdf: FPDF) -> None:
        pdf.set_font("Helvetica", "B", 16)
        pdf.cell(0, 10, "Relatório de Conciliacao Bancária", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(4)

    def _escrever_resumo(self, pdf: FPDF, resultado: ResultadoConciliacao) -> None:
        pdf.set_font("Helvetica", "", 11)
        pdf.cell(0, 8, f"Conciliados: {len(resultado.conciliados)}", new_x="LMARGIN", new_y="NEXT")
        pdf.cell(0, 8, f"Somente no extrato: {len(resultado.apenas_extrato)}", new_x="LMARGIN", new_y="NEXT")
        pdf.cell(0, 8, f"Somente no livro-caixa: {len(resultado.apenas_livro)}", new_x="LMARGIN", new_y="NEXT")
        pdf.cell(0, 8, f"Divergentes: {len(resultado.divergentes)}", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(6)
    
    def _escrever_secao_lancamentos(self, pdf: FPDF, titulo: str, lancamentos: list) -> None:
        pdf.set_font("Helvetica", "B", 13)
        pdf.cell(0, 8, titulo, new_x="LMARGIN", new_y="NEXT")

        pdf.set_font("Helvetica", "", 10)
        if not lancamentos:
            pdf.cell(0, 6, "Nenhum lancamento.", new_x="LMARGIN", new_y="NEXT")
        for lancamento in lancamentos:
            linha = f"{lancamento.data} | R$ {lancamento.valor:.2f} | {lancamento.descricao}"
            pdf.cell(0, 6, linha, new_x="LMARGIN", new_y="NEXT")

        pdf.ln(4)
    
    def _escrever_secao_divergencias(self, pdf: FPDF, resultado: ResultadoConciliacao) -> None:
        pdf.set_font("Helvetica", "B", 13)
        pdf.cell(0, 8, "Divergencias de Valor", new_x="LMARGIN", new_y="NEXT")

        pdf.set_font("Helvetica", "", 10)
        if not resultado.divergentes:
            pdf.cell(0, 6, "Nenhuma divergencia.", new_x="LMARGIN", new_y="NEXT")
        for divergencia in resultado.divergentes:
            linha = (
                f"{divergencia.lancamento_extrato.descricao} | "
                f"Extrato: R$ {divergencia.lancamento_extrato.valor:.2f} | "
                f"Livro: R$ {divergencia.lancamento_livro.valor:.2f}"
            )
            pdf.cell(0, 6, linha, new_x="LMARGIN", new_y="NEXT")