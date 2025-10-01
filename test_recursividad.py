import pytest

from recursividad import (
    cuentaLetras,
    obtieneMenosFrecuentes,
    procesaPalabra,
)


@pytest.mark.parametrize(
    "texto, esperado",
    [
        ("aabbc", {"a": 2, "b": 2, "c": 1}),
        ("abcabcabc", {"a": 3, "b": 3, "c": 3}),
        ("", {}),
        ("z", {"z": 1}),
        ("aa bb cc dd e", {"a": 2, " ": 4, "b": 2, "c": 2, "d": 2, "e": 1}),
    ],
)
def test_cuentaLetras(texto, esperado):
    assert cuentaLetras(texto) == esperado


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ({"a": 3, "b": 1, "c": 2}, [(1, "b"), (2, "c")]),
        ({"x": 5, "y": 2, "z": 2}, [(2, "y"), (2, "z")]),  # orden alfabético
        ({"a": 1, "b": 1, "c": 1}, [(1, "a"), (1, "b")]),
        ({"m": 1}, [(1, "m")]),  # solo uno
        ({}, []),
        ({"a": 2, "b": 2, "c": 3, "d": 3}, [(2, "a"), (2, "b")]),
        (
            {"d": 1, "b": 1, "a": 2, "c": 3},
            [(1, "b"), (1, "d")],
        ),  # 'b' < 'd' alfabéticamente
    ],
)
def test_obtieneMenosFrecuentes(entrada, esperado):
    assert obtieneMenosFrecuentes(entrada) == esperado


@pytest.mark.parametrize(
    "texto, esperado",
    [
        ("anita lava la tina", ["an", "ta la", "a la t", "na"]),
        (
            "el veloz murciélago hindú comía feliz cardillo y kiwi",
            ["el veloz murciéla", "o hindú comía ", "eliz cardillo y kiwi"],
        ),
        ("AAAAA BBBBBB", ["BBBBBB"]),
        (
            "python y pytest, una dupla poderosa.",
            ["python y pytest", " una dupla poderosa"],
        ),
    ],
)
def test_splitRecursivo(texto, esperado):
    res = procesaPalabra(texto)
    assert esperado == res
