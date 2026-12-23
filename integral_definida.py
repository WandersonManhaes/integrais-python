"""Integral definida de uma função digitada, entre dois limites."""
from tokenize import TokenError

import mpmath
import sympy as sp

from leitura import ler_funcao, ler_numero, x


def pontos_de_corte(f, inferior, superior):
    """Devolve os limites e as singularidades de f entre eles, em ordem."""
    menor, maior = sorted((inferior, superior), key=sp.N)
    try:
        pontos = sp.singularities(f, x, sp.Interval(menor, maior))
        internos = [p for p in pontos if menor < p < maior]
    except (NotImplementedError, TypeError, ValueError):
        internos = []
    return [menor, *sorted(internos, key=sp.N), maior]


def integral_definida(f, inferior, superior):
    """Devolve (valor exato ou None, valor aproximado).

    O intervalo é dividido nas singularidades de f, porque a integral só
    converge se convergir em cada parte.
    """
    if inferior == superior:
        return sp.Integer(0), sp.Integer(0)

    cortes = pontos_de_corte(f, inferior, superior)
    sinal = 1 if cortes[0] == inferior else -1

    partes = [sp.integrate(f, (x, a, b)) for a, b in zip(cortes, cortes[1:])]
    for parte in partes:
        if parte is sp.nan or parte.has(sp.oo, -sp.oo, sp.zoo, sp.AccumBounds):
            raise ValueError("a integral não converge nesse intervalo.")

    total = sum(partes)
    if not total.has(sp.Integral):
        exato = sp.simplify(sinal * total)
        aproximado = sp.N(exato, 10)
        if abs(sp.im(aproximado)) > 1e-9:
            raise ValueError("a função não é real em todo o intervalo.")
        return exato, sp.re(aproximado)

    # Sem primitiva conhecida: integração numérica.
    funcao = sp.lambdify(x, f, "mpmath")
    limites = [mpmath.mpf(str(sp.N(p, 20))) for p in cortes]
    valor, erro = mpmath.quad(funcao, limites, error=True)
    if mpmath.im(valor) != 0:
        raise ValueError("a função não é real em todo o intervalo.")
    if not mpmath.isfinite(valor) or erro > 1e-6 * max(1, abs(valor)):
        raise ValueError("a integração numérica não convergiu.")
    return None, sp.N(sinal * sp.Float(valor), 10)


if __name__ == "__main__":
    print("Exemplos de função: x^2   sen(x)   x * e^x   1/(1 + x^2)")
    print("Exemplos de limite: 0   1/2   pi   inf   -inf")
    try:
        f = ler_funcao(input("f(x) = "))
        inferior = ler_numero(input("Limite inferior = "))
        superior = ler_numero(input("Limite superior = "))

        exato, aproximado = integral_definida(f, inferior, superior)
        if exato is not None:
            print("Valor exato      =", exato)
        print("Valor aproximado =", aproximado)
    except (SyntaxError, TokenError, TypeError, AttributeError):
        print("Expressão inválida. Confira os parênteses e os operadores.")
    except ValueError as erro:
        print("Erro:", erro)
