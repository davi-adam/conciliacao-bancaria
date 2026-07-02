# Conciliação Bancária Automatizada

Robô de RPA em Python que automatiza o processo de conciliação bancária: compara os lançamentos de um extrato bancário com os lançamentos do livro-caixa interno de uma empresa, identifica divergências e gera um relatório em PDF.

## O problema que resolve

Em empresas, é comum precisar conferir manualmente se todo lançamento que aparece no extrato do banco também está registrado no controle financeiro interno (e vice-versa). Esse processo, feito à mão, é lento e sujeito a erro humano. Este projeto automatiza essa conferência.

## Funcionalidades

- Leitura de extrato bancário e livro-caixa em formato CSV (com colunas diferentes entre os dois arquivos)
- Identificação automática de:
  - Lançamentos conciliados (batem nos dois arquivos)
  - Lançamentos que existem apenas no extrato
  - Lançamentos que existem apenas no livro-caixa
  - Lançamentos com valor divergente entre os dois arquivos
- Geração de relatório em PDF com resumo e detalhamento de cada categoria
- Testes automatizados cobrindo os principais cenários

## Tecnologias e bibliotecas

- **Python 3.12**
- **pandas** — leitura e manipulação dos dados tabulares
- **openpyxl** — suporte a arquivos Excel
- **fpdf2** — geração do relatório em PDF
- **pytest** — testes automatizados

## Arquitetura do projeto

O projeto segue princípios de Clean Code e Responsabilidade Única (SRP), separando o sistema em camadas independentes:

```
src/
├── models/      # Representação dos dados (Lancamento, ResultadoConciliacao)
├── readers/     # Leitura dos arquivos de entrada (CSV → Lancamento)
├── services/    # Regra de negócio (Conciliador)
└── report/      # Geração do relatório final (PDF)
```

Cada camada depende apenas da anterior, nunca o contrário. O `Conciliador`, por exemplo, não sabe nada sobre arquivos ou PDF — apenas compara listas de `Lancamento`. Isso permite trocar qualquer peça (por exemplo, ler de Excel em vez de CSV, ou gerar relatório em outro formato) sem impactar o resto do sistema.

## Estrutura de pastas

```
conciliacao-bancaria/
├── data/
│   ├── raw/              # arquivos de entrada (extrato, livro-caixa)
│   └── output/            # relatório gerado
├── src/
│   ├── models/
│   ├── readers/
│   ├── services/
│   └── report/
├── tests/
├── main.py
├── requirements.txt
└── README.md
```

## Como executar

1. Clone o repositório e entre na pasta do projeto:
```bash
git clone https://github.com/SEU_USUARIO/conciliacao-bancaria.git
cd conciliacao-bancaria
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Coloque os arquivos de entrada em `data/raw/`:
   - `extrato.csv` (colunas: `data`, `historico`, `valor`)
   - `livro_caixa.csv` (colunas: `data_lancamento`, `descricao`, `valor`)

4. Execute:
```bash
python main.py
```

5. O relatório será gerado em `data/output/relatorio.pdf`

## Como rodar os testes

```bash
pytest tests/ -v
```

## Possíveis evoluções futuras

- Suporte a arquivos Excel (`.xlsx`) além de CSV
- Interface web para upload dos arquivos (Flask)
- Envio automático do relatório por e-mail
- Suporte a múltiplas contas bancárias em um único processamento