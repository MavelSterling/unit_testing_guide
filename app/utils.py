def calcular_iva(valor: float, tasa: float = 0.19) -> float:
    if valor < 0:
        raise ValueError("El valor no puede ser negativo")
    return round(valor * tasa, 2)

