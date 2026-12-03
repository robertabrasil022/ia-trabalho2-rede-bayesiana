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