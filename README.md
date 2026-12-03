# Rede Bayesiana do farol de bicicleta a dínamo

Disciplina: Inteligência Artificial (UFAM), 2º Trabalho, Prof. Edjard Mota
Aluna: Roberta Graziela de Oliveira Brasil

## 1ª Questão

### (a) Rede bayesiana de causalidade

Arestas: Str → R, Flw → R, R → V, V → Li, B → Li, K → Li.

```mermaid
flowchart TD
    Str --> R
    Flw --> R
    R --> V
    V --> Li
    B --> Li
    K --> Li
```

Justificativa:
- Str e Flw são independentes entre si e ambas podem fazer o dínamo deslizar, então Str → R e Flw → R.
- P(V | R, Str) = P(V | R) e P(V | R, Flw) = P(V | R): conhecendo R, Str e Flw não acrescentam nada sobre V. O único pai de V é R.
- P(Li | V, R) = P(Li | V): R não é pai de Li. Os pais de Li são V, B e K, como a tabela do enunciado mostra.
- B e K são independentes de Str, Flw, R e V, então não têm pais.

### (b) e (c) CPTs

Cada variável tem a tabela de seus pais. P(Li | V, B, K) já foi dada no enunciado. Valores escolhidos: o dínamo desliza mais com neve e com volante gasto, e quando desliza quase não gera tensão. Lâmpada e cabo falham raramente.

**P(Str)**

| Str | P |
|---|---|
| dry | 0,7 |
| wet | 0,2 |
| snow_covered | 0,1 |

**P(Flw)**: P(Flw=t) = 0,01 e P(Flw=f) = 0,99

**P(B)**: P(B=t) = 0,99 e P(B=f) = 0,01

**P(K)**: P(K=t) = 0,99 e P(K=f) = 0,01

**P(R | Str, Flw)**

| Str | Flw | P(R=t) | P(R=f) |
|---|---|---|---|
| dry | f | 0,0 | 1,0 |
| dry | t | 0,1 | 0,9 |
| wet | f | 0,2 | 0,8 |
| wet | t | 0,5 | 0,5 |
| snow_covered | f | 0,7 | 0,3 |
| snow_covered | t | 0,9 | 0,1 |

**P(V | R)**

| R | P(V=t) | P(V=f) |
|---|---|---|
| t | 0,04 | 0,96 |
| f | 0,99 | 0,01 |

**P(Li | V, B, K)** (dada no enunciado)

| V | B | K | P(Li=t) |
|---|---|---|---|
| t | t | t | 0,99 |
| t | t | f | 0,01 |
| t | f | t | 0,01 |
| t | f | f | 0,001 |
| f | t | t | 0,3 |
| f | t | f | 0,005 |
| f | f | t | 0,005 |
| f | f | f | 0 |