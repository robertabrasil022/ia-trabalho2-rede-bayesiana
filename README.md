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


### (e) P(V | Str = snow_covered)

Marginalizando R:

```
P(V | snow) = soma sobre R de P(V | R, snow) * P(R | snow)
            = soma sobre R de P(V | R) * P(R | snow)      (pois P(V | R, Str) = P(V | R))
```

Falta P(R | snow). Marginalizando Flw, e usando que Str e Flw são independentes, P(Flw | Str) = P(Flw):

```
P(R=t | snow) = P(R=t | snow, Flw=t) * P(Flw=t) + P(R=t | snow, Flw=f) * P(Flw=f)
              = 0,9 * 0,01 + 0,7 * 0,99
              = 0,009 + 0,693
              = 0,702
P(R=f | snow) = 1 - 0,702 = 0,298
```

Então:

```
P(V=t | snow) = P(V=t | R=t) * P(R=t | snow) + P(V=t | R=f) * P(R=f | snow)
              = 0,04 * 0,702 + 0,99 * 0,298
              = 0,02808 + 0,29502
              = 0,3231
P(V=f | snow) = 1 - 0,3231 = 0,6769
```

**Resposta: P(V=t | Str=snow_covered) = 0,3231.** Conferido com o script `rede_bicicleta.py`.


### (d) A rede não contém a aresta (Str, Li)

Uma aresta Str → Li só seria necessária se, conhecendo os pais de Li (V, B, K), saber Str ainda mudasse a probabilidade de Li. Vou mostrar que não muda.

A conjunta da rede é:

```
P(Str, Flw, R, V, B, K, Li) = P(Str) P(Flw) P(R | Str, Flw) P(V | R) P(B) P(K) P(Li | V, B, K)
```

Somando sobre Li, Flw e R (a soma de P(Li | V, B, K) sobre Li vale 1):

```
P(Str, V, B, K) = P(Str) P(B) P(K) * soma_Flw soma_R P(Flw) P(R | Str, Flw) P(V | R)
                = P(Str) P(B) P(K) P(V | Str)
```

Sem somar sobre Li:

```
P(Str, V, B, K, Li) = P(Str) P(B) P(K) P(V | Str) P(Li | V, B, K)
```

Dividindo:

```
P(Li | Str, V, B, K) = P(Str, V, B, K, Li) / P(Str, V, B, K) = P(Li | V, B, K)
```

O resultado não depende de Str, logo não há aresta (Str, Li). Em termos de d-separação: o único caminho de Str até Li é Str → R → V → Li, e observar V (pai de Li) bloqueia esse caminho.

Atenção: isso não significa que Str e Li sejam independentes. Sem condicionar em V, B, K a dependência existe, pois Str influencia Li indiretamente. O script mostra P(Li=t | Str=dry) = 0,963, P(Li=t | Str=wet) = 0,833 e P(Li=t | Str=snow_covered) = 0,513, mas todos os P(Li | Str, V, B, K) coincidem com a tabela P(Li | V, B, K).


## Como executar

```bash
python rede_bicicleta.py
```

O script calcula, por enumeração da conjunta, as respostas de (d) e (e). Usa só a biblioteca padrão do Python.