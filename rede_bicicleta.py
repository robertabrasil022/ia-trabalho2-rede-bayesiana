"""Rede bayesiana do farol de bicicleta a dinamo (Inteligencia Artificial, 2o Trabalho).

Estrutura da rede:
    Str -> R <- Flw
    R -> V
    V -> Li <- B
    K -> Li
"""
from itertools import product
import math

# Para variaveis booleanas, as tabelas guardam P(variavel = True | pais).
P_STR = {"dry": 0.7, "wet": 0.2, "snow_covered": 0.1}
P_FLW = 0.01  # P(Flw = t)
P_B = 0.99    # P(B = t)
P_K = 0.99    # P(K = t)

# P(R = t | Str, Flw)
P_R = {
    ("dry", False): 0.0,
    ("dry", True): 0.1,
    ("wet", False): 0.2,
    ("wet", True): 0.5,
    ("snow_covered", False): 0.7,
    ("snow_covered", True): 0.9,
}

# P(V = t | R)
P_V = {True: 0.04, False: 0.99}

# P(Li = t | V, B, K)  (dada no enunciado)
P_LI = {
    (True, True, True): 0.99,
    (True, True, False): 0.01,
    (True, False, True): 0.01,
    (True, False, False): 0.001,
    (False, True, True): 0.3,
    (False, True, False): 0.005,
    (False, False, True): 0.005,
    (False, False, False): 0.0,
}


def bern(p_true, valor):
    """Devolve P(X = valor) dado P(X = True) = p_true."""
    return p_true if valor else 1 - p_true


def conjunta(s, flw, r, v, b, k, li):
    """Probabilidade conjunta: produto dos CPTs, um por variavel."""
    return (
        P_STR[s]
        * bern(P_FLW, flw)
        * bern(P_R[(s, flw)], r)
        * bern(P_V[r], v)
        * bern(P_B, b)
        * bern(P_K, k)
        * bern(P_LI[(v, b, k)], li)
    )

VARIAVEIS = ["Str", "Flw", "R", "V", "B", "K", "Li"]
DOMINIOS = {
    "Str": ["dry", "wet", "snow_covered"],
    "Flw": [True, False],
    "R": [True, False],
    "V": [True, False],
    "B": [True, False],
    "K": [True, False],
    "Li": [True, False],
}


def prob(evidencia):
    """P(evidencia): soma a conjunta sobre todas as atribuicoes compativeis."""
    total = 0.0
    for valores in product(*(DOMINIOS[x] for x in VARIAVEIS)):
        atrib = dict(zip(VARIAVEIS, valores))
        if all(atrib[nome] == val for nome, val in evidencia.items()):
            total += conjunta(*valores)
    return total


def condicional(alvo, evidencia):
    """P(alvo | evidencia) = P(alvo, evidencia) / P(evidencia)."""
    return prob({**alvo, **evidencia}) / prob(evidencia)

def questao_e():
    p = condicional({"V": True}, {"Str": "snow_covered"})
    print(f"(e) P(V=t | Str=snow_covered) = {p:.5f}")
    print(f"    P(V=f | Str=snow_covered) = {1 - p:.5f}")
    return p


def questao_d():
    print("(d) Li depende de Str so atraves de V (caminho Str -> R -> V -> Li)")
    print("    Sem condicionar em V, B, K a dependencia aparece:")
    for s in DOMINIOS["Str"]:
        print(f"      P(Li=t | Str={s:13}) = {condicional({'Li': True}, {'Str': s}):.5f}")

    print("    Condicionando nos pais de Li (V, B, K), Str deixa de importar:")
    tudo_igual = True
    for v, b, k in product([True, False], repeat=3):
        esperado = P_LI[(v, b, k)]
        for s in DOMINIOS["Str"]:
            obtido = condicional({"Li": True}, {"Str": s, "V": v, "B": b, "K": k})
            if not math.isclose(obtido, esperado, abs_tol=1e-12):
                tudo_igual = False
            print(f"      P(Li=t | Str={s:13}, V={v!s:5}, B={b!s:5}, K={k!s:5}) = {obtido:.5f}  (tabela: {esperado})")
    print(f"    Todos iguais ao CPT P(Li | V,B,K)? {tudo_igual}")
    return tudo_igual


if __name__ == "__main__":
    questao_e()
    print()
    questao_d()