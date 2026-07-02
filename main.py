from src.readers import ExtratoReader, LivroCaixaReader
from src.services import Conciliador
from src.report import PdfReport

CAMINHO_EXTRATO = "data/raw/extrato.csv"
CAMINHO_LIVRO_CAIXA = "data/raw/livro_caixa.csv"
CAMINHO_RELATORIO = "data/output/relatorio.pdf"

def main() -> None:
    lancamentos_extrato = ExtratoReader.ler(CAMINHO_EXTRATO)
    lancamentos_livro = LivroCaixaReader.ler(CAMINHO_LIVRO_CAIXA)

    resultado = Conciliador.conciliar(lancamentos_extrato, lancamentos_livro)

    PdfReport.gerar(resultado, CAMINHO_RELATORIO)

    print("Conciliacao concluida.")
    print(f"Conciliados: {len(resultado.conciliados)}")
    print(f"Somente no extrato: {len(resultado.apenas_extrato)}")
    print(f"Somente no livro-caixa: {len(resultado.apenas_livro)}")
    print(f"Divergentes: {len(resultado.divergentes)}")
    print(f"Relatorio salvo em: {CAMINHO_RELATORIO}")

if __name__ == "__main__":
    main()