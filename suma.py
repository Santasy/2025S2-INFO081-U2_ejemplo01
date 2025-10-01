import os

CARPETA = "./sumas/"


def obtenerArchivos(directorio=".") -> list[str]:
    """Obtiene todos los archivos .txt válidos del directorio especificado."""
    return list(os.listdir(directorio))


def leerYProcesar(nombre_archivo: str, directorio=".") -> int:
    """Lee un archivo .txt y retorna su producto."""

    # [CONTINUA]
    ...
    return 0


def sumarResultados(archivos: list[str], directorio=".") -> int:
    """Suma todos los productos de los archivos .txt."""
    total = 0
    
    # [CONTINUA]
    ...
    return total


if __name__ == "__main__":
    # [NO MODIFICAR]

    archivos = obtenerArchivos(CARPETA)
    resultado = sumarResultados(archivos, CARPETA)
    print(f"Suma total: {resultado}")
    assert resultado == 14887425
