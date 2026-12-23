"""Leitura das expressões digitadas, usada pelos dois programas."""
import sympy as sp
from sympy.parsing.sympy_parser import (
    convert_xor,
    implicit_multiplication,
    parse_expr,
    standard_transformations,
)

x = sp.Symbol("x", real=True)

# Nomes aceitos na digitação, incluindo os usados em português.
NOMES = {
    "x": x,
    "e": sp.E,
    "sen": sp.sin,
    "tg": sp.tan,
    "ln": sp.log,
    "raiz": sp.sqrt,
    "inf": sp.oo,
}
REGRAS = standard_transformations + (convert_xor, implicit_multiplication)


def ler_funcao(texto):
    """Converte o texto em uma função de x."""
    f = parse_expr(texto, local_dict=NOMES, transformations=REGRAS)
    if f.free_symbols - {x}:
        raise ValueError("use apenas a variável x na função.")
    return f


def ler_numero(texto):
    """Converte o texto em um número (aceita pi, e, 1/2, inf, -inf)."""
    valor = parse_expr(texto, local_dict=NOMES, transformations=REGRAS)
    if valor.free_symbols:
        raise ValueError("os limites devem ser números.")
    return valor
