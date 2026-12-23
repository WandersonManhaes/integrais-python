"""Integral indefinida de uma função digitada pelo usuário."""
from tokenize import TokenError

import sympy as sp

from leitura import ler_funcao, x


def integral_indefinida(f):
    """Devolve uma primitiva de f, ou None se o SymPy não encontrar."""
    primitiva = sp.integrate(f, x)
    if primitiva.has(sp.Integral):
        return None
    return primitiva


if __name__ == "__main__":
    print("Exemplos de função: x^2   sen(x)   x * e^x   1/(1 + x^2)")
    try:
        f = ler_funcao(input("f(x) = "))
        F = integral_indefinida(f)
        if F is None:
            print("O SymPy não encontrou uma primitiva para essa função.")
        else:
            print("Integral de f(x) dx =", F, "+ C")
    except (SyntaxError, TokenError, TypeError, AttributeError):
        print("Expressão inválida. Confira os parênteses e os operadores.")
    except ValueError as erro:
        print("Erro:", erro)
