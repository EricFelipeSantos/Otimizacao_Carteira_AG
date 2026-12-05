import matplotlib.pyplot as plt

def plotar_convergencia(historico_fitness):

    plt.figure(figsize=(10, 5))

    plt.plot(historico_fitness)

    plt.title("Convergência do Algoritmo Genético")
    plt.xlabel("Geração")
    plt.ylabel("Melhor Fitness")

    plt.grid(True)
    plt.show()

def plotar_retorno(retorno_treino, retorno_validacao):

    plt.figure(figsize=(8, 5))

    valores = [
        retorno_treino * 100,
        retorno_validacao * 100
    ]

    barras = plt.bar(
        ["Treinamento", "Validação"],
        valores
    )

    plt.title("Comparação do retorno médio diário")
    plt.xlabel("Conjunto de dados")
    plt.ylabel("Retorno médio diário (%)")
    plt.grid(axis="y")

    for barra, valor in zip(barras, valores):
        plt.text(
            barra.get_x() + barra.get_width() / 2,
            barra.get_height(),
            f"{valor:.4f}%",
            ha="center",
            va="bottom"
        )

    plt.tight_layout()
    plt.show()

def plotar_risco(risco_treino, risco_validacao):

    plt.figure(figsize=(8, 5))

    valores = [
        risco_treino,
        risco_validacao
    ]

    barras = plt.bar(
        ["Treinamento", "Validação"],
        valores
    )

    plt.title("Comparação do risco da carteira")
    plt.xlabel("Conjunto de dados")
    plt.ylabel("Variância")
    plt.grid(axis="y")

    for barra, valor in zip(barras, valores):
        plt.text(
            barra.get_x() + barra.get_width() / 2,
            barra.get_height(),
            f"{valor:.8f}",
            ha="center",
            va="bottom"
        )

    plt.tight_layout()
    plt.show()
    
def plotar_experimentos(resultados, fitness_otimo):
    plt.figure(figsize=(10, 5))

    execucoes = range(1, len(resultados) + 1)

    plt.plot(
        execucoes,
        resultados,
        marker='o',
        linestyle='-',
        linewidth=1.8,
        markersize=7,
        label="AG"
    )

    plt.axhline(
        y=fitness_otimo,
        linestyle='--',
        linewidth=1.5,
        label="Ótimo global"
    )

    plt.xlabel("Execução")
    plt.ylabel("Melhor fitness")
    plt.title("Desempenho do AG nas 20 execuções")

    plt.xticks(execucoes)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    plt.show() 