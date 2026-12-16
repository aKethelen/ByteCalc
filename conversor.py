"""Conversões entre unidades de informação."""

UNIDADES = {
    "b": 1 / 8,
    "B": 1,
    "kB": 1000,
    "MB": 1000**2,
    "GB": 1000**3,
    "KiB": 1024,
    "MiB": 1024**2,
    
    "GiB": 1024**3,
}


def converter(valor: float, origem: str, destino: str) -> float:
    """Converte uma quantidade não negativa entre unidades de informação."""
    if origem not in UNIDADES or destino not in UNIDADES:
        raise ValueError("Unidade desconhecida. Confira as letras maiúsculas e minúsculas.")
    if not 0 <= valor < float("inf"):
        raise ValueError("O valor deve ser finito e não negativo.")
    return valor * UNIDADES[origem] / UNIDADES[destino]
