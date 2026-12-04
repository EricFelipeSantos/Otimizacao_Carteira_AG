
import numpy as np
import pandas as pd
import yfinance as yf
import os

acoes = [
    "PETR4.SA", "VALE3.SA", "ITUB4.SA", "BBDC4.SA",
    "BBAS3.SA", "B3SA3.SA", "ITSA4.SA", "ABEV3.SA",
    "PRIO3.SA", "BPAC11.SA", "WEGE3.SA", "RENT3.SA",
    "RAIL3.SA", "SUZB3.SA", "VIVT3.SA", "RADL3.SA",
    "EGIE3.SA", "EQTL3.SA", "SBSP3.SA", "TOTS3.SA"
]

def baixar_dados():
    caminho = "dados/precos_acoes.csv"

    if os.path.exists(caminho):
        print("Carregando dados do CSV...")
        precos = pd.read_csv(caminho, index_col=0, parse_dates=True)

    else:
        print("Baixando dados da B3...")

        precos = yf.download(
            acoes,
            period="3y",
            interval="1d",
            auto_adjust=True,
            progress=False
        )

        precos = precos["Close"]

        # Cria a pasta, caso não exista
        os.makedirs("dados", exist_ok=True)

        # Salva os dados
        precos.to_csv(caminho)

        print("Dados salvos com sucesso!")

    return precos

def gerar_dados():
    precos = baixar_dados()

    # Calcula os retornos diários
    retornos = precos.pct_change().dropna()

    # Separa treinamento e validação
    dados_treino = retornos.iloc[:500]
    dados_validacao = retornos.iloc[500:]

    return dados_treino, dados_validacao

