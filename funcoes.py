import numpy as np

def calcular_retorno(carteira, dados):
    retornos_medios = dados.mean() 

    retorno = np.sum(carteira * retornos_medios) / 5

    return retorno

def calcular_risco(carteira, dados):
    retornos_carteira = dados.dot(carteira) / 5

    risco = retornos_carteira.var()

    return risco

def normalizar(valor, minimo, maximo):

    if maximo == minimo:
        return 0

    return (valor - minimo) / (maximo - minimo)

def calcular_objetivo(retorno_normalizado, risco_normalizado, peso_risco):

    objetivo = retorno_normalizado - peso_risco * risco_normalizado
    
    return objetivo

