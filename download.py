"""Estimativa de tempo de download baseada na velocidade informada."""

import math
from conversor import converter


def calcular_tempo(tamanho: float, unidade: str, velocidade_mbps: float) -> float:
    """Retorna a duração teórica em segundos, sem overhead de rede."""
    if not math.isfinite(velocidade_mbps) or velocidade_mbps <= 0:
        raise ValueError("A velocidade deve ser um número positivo e finito.")
    total_bytes = converter(tamanho, unidade, "B")
    return total_bytes * 8 / (velocidade_mbps * 1_000_000)


def formatar_tempo(segundos: float) -> str:
    if segundos < 60:
        return f"{segundos:.2f} segundos"
    if segundos < 3600:
        return f"{segundos / 60:.2f} minutos"
    return f"{segundos / 3600:.2f} horas"
