import numpy as np
from itertools import combinations

from funcoes import (
    calcular_retorno,
    calcular_risco,
    normalizar,
    calcular_objetivo
) 

def gerar_individuo(quantidade_acoes, quantidade_selecionadas):
    individuo = np.zeros(quantidade_acoes, dtype=int)

    indices = np.random.choice(
        quantidade_acoes,
        quantidade_selecionadas,
        replace=False
    )

    individuo[indices] = 1

    return individuo

def gerar_populacao(tamanho_populacao, quantidade_acoes, quantidade_selecionadas):

    populacao = []

    for _ in range(tamanho_populacao):
        individuo = gerar_individuo(quantidade_acoes, quantidade_selecionadas)
        populacao.append(individuo)

    return populacao

def calcular_limites(dados, quantidade_selecionadas):

    retornos = []
    riscos = []

    for combinacao in combinations(range(dados.shape[1]), quantidade_selecionadas):

        individuo = np.zeros(dados.shape[1], dtype=int)

        individuo[list(combinacao)] = 1

        retorno = calcular_retorno(individuo, dados)
        risco = calcular_risco(individuo, dados)

        retornos.append(retorno)
        riscos.append(risco)

    return (
        min(retornos),
        max(retornos),
        min(riscos),
        max(riscos)
    )


def avaliar_individuo(individuo, dados, limites, peso_risco):
    retorno = calcular_retorno(individuo, dados)
    risco = calcular_risco(individuo, dados)
    retorno_normalizado = normalizar(retorno, limites[0], limites[1])
    risco_normalizado = normalizar(risco, limites[2], limites[3])
    fitness = calcular_objetivo(
        retorno_normalizado,
        risco_normalizado,
        peso_risco
    )
    return fitness

def busca_exaustiva(dados, limites, quantidade_acoes, quantidade_selecionadas, peso_risco):

    melhor_individuo = None
    melhor_fitness = float("-inf")

    for combinacao in combinations(
        range(quantidade_acoes),
        quantidade_selecionadas
    ):

        individuo = np.zeros(quantidade_acoes, dtype=int)
        individuo[list(combinacao)] = 1

        fitness = avaliar_individuo(individuo, dados, limites, peso_risco)

        if fitness > melhor_fitness:
            melhor_fitness = fitness
            melhor_individuo = individuo.copy()

    return melhor_individuo, melhor_fitness

    
def selecao_torneio(populacao, fitness, tamanho_torneio):
    indices = np.random.choice(
        len(populacao),
        tamanho_torneio,
        replace=False
    )

    melhor = max(indices, key=lambda i: fitness[i])

    return populacao[melhor]

def reparar_individuo(individuo, quantidade_selecionadas):
    
    selecionados = np.where(individuo == 1)[0]
    nao_selecionados = np.where(individuo == 0)[0]

    if len(selecionados) > quantidade_selecionadas:
        remover = np.random.choice(
            selecionados,
            len(selecionados) - quantidade_selecionadas,
            replace=False
        )

        individuo[remover] = 0

    elif len(selecionados) < quantidade_selecionadas:
        adicionar = np.random.choice(
            nao_selecionados,
            quantidade_selecionadas - len(selecionados),
            replace=False
        )

        individuo[adicionar] = 1

    return individuo

def individuo_valido(individuo, quantidade_selecionadas):
    return np.sum(individuo) == quantidade_selecionadas

def cruzamento(pai1, pai2, quantidade_selecionadas):
    ponto = np.random.randint(1, len(pai1))

    filho1 = np.concatenate((
        pai1[:ponto],
        pai2[ponto:]
    ))

    filho2 = np.concatenate((
        pai2[:ponto],
        pai1[ponto:]
    ))

    filho1 = reparar_individuo(filho1, quantidade_selecionadas)
    filho2 = reparar_individuo(filho2, quantidade_selecionadas)

    return filho1, filho2

def mutacao(individuo, taxa_mutacao):    
    
    individuo = individuo.copy()

    if np.random.rand() < taxa_mutacao:
        selecionados = np.where(individuo == 1)[0]
        nao_selecionados = np.where(individuo == 0)[0]

        remover = np.random.choice(selecionados)
        adicionar = np.random.choice(nao_selecionados)

        individuo[remover] = 0
        individuo[adicionar] = 1

    return individuo

def executar_ag(dados, limites, tamanho_populacao, geracoes,
                tamanho_torneio, taxa_mutacao,
                quantidade_acoes, quantidade_selecionadas, peso_risco):

    populacao = gerar_populacao(
        tamanho_populacao,
        quantidade_acoes,
        quantidade_selecionadas
    )


    fitness = [
        avaliar_individuo(individuo, dados, limites, peso_risco)
        for individuo in populacao
    ]

    melhor_indice = np.argmax(fitness)
    melhor_fitness = fitness[melhor_indice]
    melhor_individuo = populacao[melhor_indice].copy()
    historico_fitness = [melhor_fitness]

    for geracao in range(geracoes):

        nova_populacao = [melhor_individuo.copy()]

        while len(nova_populacao) < tamanho_populacao:

            pai1 = selecao_torneio(
                populacao, fitness, tamanho_torneio
            )
            pai2 = selecao_torneio(
                populacao, fitness, tamanho_torneio
            )

            filho1, filho2 = cruzamento(
                pai1, pai2, quantidade_selecionadas
            )

            filho1 = mutacao(filho1, taxa_mutacao)
            filho2 = mutacao(filho2, taxa_mutacao)

            nova_populacao.append(filho1)

            if len(nova_populacao) < tamanho_populacao:
                nova_populacao.append(filho2)

        for individuo in nova_populacao:
            if not individuo_valido(individuo, quantidade_selecionadas):
                raise ValueError("Indivíduo inválido: quantidade de ações incorreta.")

        populacao = nova_populacao

        fitness = [
            avaliar_individuo(individuo, dados, limites, peso_risco)
            for individuo in populacao
        ]

        melhor_indice = np.argmax(fitness)

        if fitness[melhor_indice] > melhor_fitness:
            melhor_fitness = fitness[melhor_indice]
            melhor_individuo = populacao[melhor_indice].copy()
        historico_fitness.append(melhor_fitness)

    return melhor_individuo, melhor_fitness, historico_fitness

