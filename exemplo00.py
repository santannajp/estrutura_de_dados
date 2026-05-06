print("Esse é o meu print de estrutura de dados")

valor_1 = 10
valor_2 = 20


def soma(valor_1: float, valor2 : float) -> float:
    """
    Função que soma dois valores float e retorna float
    """
    valor_3 = valor_1 + valor2
    return valor_3

valor_4 = soma(valor_1, valor_2)

print(valor_4)

from typing import List

def calcular_media(valores: List[float]) -> float:
    return sum(valores) / len(valores)

media_fibo = calcular_media([1,2,3,5,8,13,21,34])

print(media_fibo)

def filtrar_acima_de(valores: List[float], limite: float) -> List[float]:
    resultado = []
    for valor in valores:
        if valor > limite:
            resultado.append(valor)
    return resultado

print(filtrar_acima_de([1,2,3,5,8,13,21,34], 10))

def contar_valores_unicos(lista: List[int]) -> int:
    return len(set(lista))

print(contar_valores_unicos([1,1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,0,0]))

