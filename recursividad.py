from collections import defaultdict


def cuentaLetras(texto: str) -> dict:
    """Cuenta la frecuencia de las letras existentes en el texto."""
    return {}


def obtieneMenosFrecuentes(d_frec: dict) -> list[tuple]:
    """Retorna únicamente los dos elementos menos frecuentes.
    El retorno debe incluír a la frecuencia y el caracter en forma de tupla.
    Si hay frecuencias que coinciden, se debe priorizar por orden alfabético.
    """
    return []


# [CONTINUA] Implementa acá tu función recursiva:
...


def procesaPalabra(texto: str) -> list[str]:
    """Dentro de esta función debes realizar todo el proceso con una palabra:
    1) Calcular sus frecuencias.
    2) Obtener los menos frecuentes.
    3) Procesar recursivo.
    4) Retornar el arreglo resultante.
    """
    d_frec = cuentaLetras(palabra)
    frecuencias = obtieneMenosFrecuentes(d_frec)

    # [CONTINUA] Utiliza acá tu función recursiva:
    ...

    # res = ...
    return []


if __name__ == "__main__":
    # [NO MODIFICAR]

    palabras = [
        "anita lava la tina",
        "el veloz murciélago hindú comía feliz cardillo y kiwi",
        "AAAAA BBBBBB",
        "python y pytest, una dupla poderosa.",
    ]

    for palabra in palabras:
        print("\n", palabra)
        res = procesaPalabra(palabra)
        print(res)
