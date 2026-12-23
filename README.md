# Integrais em Python

Dois programas que calculam a integral de uma função digitada pelo usuário, com a biblioteca SymPy.

| Arquivo | Entrada | Saída |
|---|---|---|
| `integral_indefinida.py` | a função | a primitiva, mais a constante C |
| `integral_definida.py` | a função e os limites inferior e superior | o valor exato, quando existe, e o valor aproximado |
| `leitura.py` | | código comum que interpreta o que foi digitado |

## Como executar

Baixe os três arquivos `.py` na mesma pasta e rode:

```
pip install -r requirements.txt
python integral_indefinida.py
python integral_definida.py
```

## Exemplos

```
f(x) = x^2
Integral de f(x) dx = x**3/3 + C
```

```
f(x) = sen(x)
Limite inferior = 0
Limite superior = pi
Valor exato      = 2
Valor aproximado = 2.000000000
```

Na saída, `**` indica potência. Na entrada, `x^2` e `x**2` são aceitos.

## O que se pode digitar

- Funções: `sen` ou `sin`, `cos`, `tg` ou `tan`, `ln` ou `log` (base e), `exp`, `raiz` ou `sqrt`
- Constantes: `e` e `pi`
- Limites infinitos: `inf` e `-inf`

## Limitações

- Nem toda função tem primitiva em termos de funções conhecidas. Nesse caso, a integral indefinida não é exibida e a definida é calculada numericamente.
- O SymPy escreve a primitiva de `1/x` como `log(x)`, válida para x > 0. No caso geral, é ln|x|.
