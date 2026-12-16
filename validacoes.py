"""Funções para leitura e validação de entradas do terminal."""

import math
from conversor import UNIDADES


def ler_numero(mensagem: str, *, positivo: bool = False) -> float:
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(texto)
            if not math.isfinite(valor) or valor < 0 or (positivo and valor == 0):
                raise ValueError
            return valor
        except ValueError:
            print("Entrada inválida. Digite um número " + ("maior que zero." if positivo else "não negativo."))


def ler_unidade(mensagem: str) -> str:
    while True:
        unidade = input(mensagem).strip()
        if unidade in UNIDADES:
            return unidade
        print("Unidade inválida. Use uma destas: " + ", ".join(UNIDADES))
