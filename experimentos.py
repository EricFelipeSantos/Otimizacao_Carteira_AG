import numpy as np
from algoritmo_genetico import executar_ag

def executar_experimentos(
    dados_treino,
    limites,
    tamanho_populacao,
    geracoes,
    tamanho_torneio,
    taxa_mutacao,
    quantidade_acoes,
    quantidade_selecionadas,
    peso_risco,
    quantidade_execucoes=20
):
    resultados = []

    for execucao in range(quantidade_execucoes):
        melhor_individuo, melhor_fitness, historico = executar_ag(
            dados_treino,
            limites,
            tamanho_populacao,
            geracoes,
            tamanho_torneio,
            taxa_mutacao,
            quantidade_acoes,
            quantidade_selecionadas,
            peso_risco
        )

        resultados.append(melhor_fitness)

        print(f"Execução {execucao + 1}: Fitness = {melhor_fitness:.6f}")

    return resultados

def analisar_resultados(resultados):

    print("\n===== ANÁLISE DOS EXPERIMENTOS =====")

    print("Melhor fitness:", np.max(resultados))
    print("Pior fitness:", np.min(resultados))
    print("Fitness médio:", np.mean(resultados))
    print("Desvio padrão:", np.std(resultados)) 

