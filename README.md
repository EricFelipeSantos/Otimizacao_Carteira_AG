# Otimização de Carteiras com Algoritmo Genético

Projeto acadêmico que implementa um Algoritmo Genético binário para selecionar 5 ações entre 20 ativos da B3, buscando maximizar o retorno e minimizar o risco de uma carteira de investimentos.

## Tecnologias utilizadas

- Python
- NumPy
- Pandas
- Matplotlib
- yfinance

## Parâmetros do algoritmo

| Parâmetro | Valor |
|---|---:|
| População | 50 |
| Gerações | 100 |
| Torneio | 3 |
| Taxa de mutação | 0,01 |
| Ativos selecionados | 5 |
| Execuções | 20 |
| Semente aleatória | 42 |

## Estrutura do projeto

- `dados.py`: obtenção e preparação dos dados.
- `funcoes.py`: cálculos de retorno, risco e função objetivo.
- `algoritmo_genetico.py`: implementação do AG e busca exaustiva.
- `experimentos.py`: execução e análise dos experimentos.
- `graficos.py`: geração dos gráficos.
- `main.py`: execução principal.

## Como executar

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute:

```bash
python main.py
```

## Dados

São utilizados dados históricos de ações da B3, obtidos por meio do Yahoo Finance.

## Finalidade

Projeto desenvolvido para fins acadêmicos, sem constituir recomendação de investimento.
