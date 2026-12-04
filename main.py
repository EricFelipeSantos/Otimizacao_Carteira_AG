import numpy as np

from dados import gerar_dados, acoes

from algoritmo_genetico import (
    executar_ag,
    calcular_limites,
    busca_exaustiva,
    avaliar_individuo
)

from funcoes import calcular_retorno, calcular_risco

from experimentos import executar_experimentos, analisar_resultados

from graficos import plotar_convergencia, plotar_retorno, plotar_risco, plotar_experimentos

# Parâmetros do algoritmo genético

TAMANHO_POPULACAO = 50
GERACOES = 100
TAMANHO_TORNEIO = 3
TAXA_MUTACAO = 0.01

# Parâmetros do problema
QUANTIDADE_ACOES = 20
QUANTIDADE_SELECIONADAS = 5
PESO_RISCO = 0.5


def main():
    np.random.seed(42)

    dados_treino, dados_validacao = gerar_dados()

    limites = calcular_limites(
        dados_treino,
        QUANTIDADE_SELECIONADAS
    )

    resultados = executar_experimentos(
        dados_treino,
        limites,
        TAMANHO_POPULACAO,
        GERACOES,
        TAMANHO_TORNEIO,
        TAXA_MUTACAO,
        QUANTIDADE_ACOES,
        QUANTIDADE_SELECIONADAS,
        PESO_RISCO,
        quantidade_execucoes=20
    )

    analisar_resultados(resultados)

    melhor_individuo, melhor_fitness, historico = executar_ag(
        dados_treino,
        limites,
        TAMANHO_POPULACAO,
        GERACOES,
        TAMANHO_TORNEIO,
        TAXA_MUTACAO,
        QUANTIDADE_ACOES,
        QUANTIDADE_SELECIONADAS,
        PESO_RISCO
    )

    melhor_individuo_exaustivo, melhor_fitness_exaustivo = busca_exaustiva(
        dados_treino,
        limites,
        QUANTIDADE_ACOES,
        QUANTIDADE_SELECIONADAS,
        PESO_RISCO
    )

    plotar_experimentos(resultados, melhor_fitness_exaustivo)

    fitness_validacao = avaliar_individuo(
        melhor_individuo,
        dados_validacao,
        limites,
        PESO_RISCO
    )

    retorno_validacao = calcular_retorno(
        melhor_individuo,
        dados_validacao
    )

    risco_validacao = calcular_risco(
        melhor_individuo,
        dados_validacao
    )

    retorno_treino = calcular_retorno(
        melhor_individuo,
        dados_treino
    )

    risco_treino = calcular_risco(
        melhor_individuo,
        dados_treino
    )

    print("Dados carregados com sucesso!")
    print("Treinamento:", dados_treino.shape)
    print("Validação:", dados_validacao.shape)

    acoes_selecionadas = [
            acoes[i]
            for i in range(len(melhor_individuo))
            if melhor_individuo[i] == 1
        ]
    print("Ações selecionadas:", acoes_selecionadas)
    print("Melhor fitness:", melhor_fitness)

    print("\n===== BUSCA EXAUSTIVA =====")
    print("Melhor indivíduo:", melhor_individuo_exaustivo)
    print("Melhor fitness:", melhor_fitness_exaustivo)

    print("\n===== COMPARAÇÃO TREINAMENTO E VALIDAÇÃO =====")
    print("Retorno no treinamento:", retorno_treino)
    print("Risco no treinamento:", risco_treino)
    print("Retorno na validação:", retorno_validacao)
    print("Risco na validação:", risco_validacao)

    print("\n===== AVALIAÇÃO NA VALIDAÇÃO =====")
    print("Fitness na validação:", fitness_validacao)

    plotar_convergencia(historico)

    plotar_retorno(retorno_treino, retorno_validacao)

    plotar_risco(risco_treino, risco_validacao)

main()