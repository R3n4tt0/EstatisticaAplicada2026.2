# Estatística Aplicada 2026.2 — Dashboard de Ações

Aplicativo web em **Python** e **Streamlit** para consultar e visualizar o histórico de preços de fechamento (último 1 ano) de ações usando dados do **Yahoo Finance** (`yfinance`) e gráficos interativos com **Plotly**.

## Estrutura do projeto

```text
.
├── app.py                  # Interface Streamlit (barra lateral + gráfico)
├── functions/
│   ├── __init__.py         # Marca a pasta como pacote Python
│   ├── data.py             # Função download_data(ticker) com period='1y'
│   └── plot.py             # Função plot_history(ticker) com gráfico Plotly
├── rascunhos/
│   └── draft.py            # Rascunho preservado (testes de médias móveis ME9/ME72)
├── requirements.txt        # Dependências do projeto
└── .gitignore              # Arquivos ignorados pelo Git
```

## Pré-requisitos

- **Python 3.10+** instalado
- Conexão com a internet (necessária para baixar os pacotes e consultar os dados do Yahoo Finance)

## Como instalar as dependências

Recomendado usar um ambiente virtual (`.venv` já está listado no `.gitignore`):

```bash
# 1. Criar o ambiente virtual
python3 -m venv .venv

# 2. Ativar o ambiente virtual
# Linux / macOS:
source .venv/bin/activate
# Windows (PowerShell):
# .venv\Scripts\Activate.ps1

# 3. Instalar as bibliotecas
pip install -r requirements.txt
```

## Como rodar o aplicativo

Com o ambiente virtual ativo e dentro da pasta do projeto, execute:

```bash
streamlit run app.py
```

O Streamlit abrirá automaticamente no navegador (por padrão em `http://localhost:8501`).

Na **barra lateral**, digite o código (ticker) de qualquer ação ou criptoativo aceito pelo Yahoo Finance, por exemplo:

- `AAPL` (Apple — padrão)
- `MSFT` (Microsoft)
- `TSLA` (Tesla)
- `NVDA` (NVIDIA)
- `PETR4.SA` (Petrobras)
- `BTC-USD` (Bitcoin em dólar)
