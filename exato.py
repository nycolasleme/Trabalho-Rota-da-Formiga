"""Métodos exatos de referência: força bruta e Held-Karp (programação dinâmica).

Ambos partem do índice 0 (depósito). Com fim=None a rota é fechada (retorna ao 0);
com fim=k a rota é um caminho aberto que visita todos os pontos e termina em k."""
import itertools
import time
import numpy as np


def forca_bruta(D, fim=None):
    t0 = time.perf_counter()
    n = len(D)
    meio = [k for k in range(1, n) if k != fim]
    melhor, rota = np.inf, None
    for perm in itertools.permutations(meio):
        r = (0,) + perm + ((fim,) if fim is not None else ())
        c = sum(D[r[k], r[k + 1]] for k in range(len(r) - 1)) + (D[r[-1], 0] if fim is None else 0.0)
        if c < melhor:
            melhor, rota = c, list(r)
    return {"rota": rota, "custo": melhor, "tempo": time.perf_counter() - t0}


def held_karp(D, fim=None):
    """Ótimo exato do TSP assimétrico em O(2^n n^2) (rota fechada ou caminho aberto até `fim`)."""
    t0 = time.perf_counter()
    n = len(D)
    m = n - 1
    f = None if fim is None else fim - 1          # posição do destino no vetor de estados
    INF = np.inf
    full = (1 << m) - 1
    dp = np.full((1 << m, m), INF)
    pai = np.full((1 << m, m), -1, dtype=int)
    for j in range(m):
        if j == f and m > 1:                       # o destino só pode ser o último ponto
            continue
        dp[1 << j, j] = D[0, j + 1]
    for mask in range(1, 1 << m):
        for j in range(m):
            if not (mask >> j) & 1 or dp[mask, j] == INF:
                continue
            for k in range(m):
                if (mask >> k) & 1:
                    continue
                nm = mask | (1 << k)
                if k == f and nm != full:
                    continue
                c = dp[mask, j] + D[j + 1, k + 1]
                if c < dp[nm, k]:
                    dp[nm, k], pai[nm, k] = c, j
    if f is None:
        fecho = [dp[full, j] + D[j + 1, 0] for j in range(m)]
        j = int(np.argmin(fecho))
        custo = fecho[j]
    else:
        j, custo = f, dp[full, f]
    rota, mask = [], full
    while j != -1:
        rota.append(j + 1)
        pj = pai[mask, j]
        mask ^= (1 << j)
        j = pj
    return {"rota": [0] + rota[::-1], "custo": custo, "tempo": time.perf_counter() - t0}
