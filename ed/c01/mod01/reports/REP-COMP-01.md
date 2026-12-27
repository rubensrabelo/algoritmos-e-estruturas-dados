# Relatório de Benchmark: Busca Simples vs. Busca Binária (Iterativo vs. Recursivo)

## 1. Objetivo e Metodologia
Este experimento avalia o comportamento prático de algoritmos de busca sob a ótica da **análise assintótica (Notação Big O)** e do **custo de gerenciamento de pilha (*Call Stack*)** em Python.

* **Cenário testado:** Pior caso (busca pelo último elemento da lista ordenada, `target = n - 1`).
* **Volumetria ($N$):** `100`, `950`, `5.000`, `1.000.000` e `20.000.000` de elementos inteiros.
* **Métricas coletadas:**
  * **Tempo de execução (ms):** Medido com `time.perf_counter()`.
  * **Pico de memória (KB):** Rastreado durante a execução com `tracemalloc`.
  * **Estabilidade:** Capacidade de concluir a execução sem estourar o limite padrão de recursão do Python (~1.000 frames).

---

## 2. Resultados Obtidos

| Tamanho ($N$) | Algoritmo | Paradigma | Tempo (ms) | Memória (KB) | Status |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **100** | Busca Simples | Iterativo | `0.0075` | `0.16` | OK |
| **100** | Busca Simples | Recursivo | `0.0125` | `0.02` | OK |
| **100** | Busca Binária | Iterativo | `0.0024` | `0.00` | OK |
| **100** | Busca Binária | Recursivo | `0.0023` | `0.00` | OK |
| **950** | Busca Simples | Iterativo | `0.2234` | `0.17` | OK |
| **950** | Busca Simples | Recursivo | `6.4974` | `21.68` | OK |
| **950** | Busca Binária | Iterativo | `0.0164` | `0.16` | OK |
| **950** | Busca Binária | Recursivo | `0.0157` | `0.62` | OK |
| **5.000** | Busca Simples | Iterativo | `1.2760` | `0.17` | OK |
| **5.000** | Busca Simples | Recursivo | `-` | `-` | **CRASH (`RecursionError`)** |
| **5.000** | Busca Binária | Iterativo | `0.0179` | `0.16` | OK |
| **5.000** | Busca Binária | Recursivo | `0.0395` | `0.81` | OK |
| **1.000.000** | Busca Simples | Iterativo | `256.1220` | `0.17` | OK |
| **1.000.000** | Busca Simples | Recursivo | `-` | `-` | **CRASH (`RecursionError`)** |
| **1.000.000** | Busca Binária | Iterativo | `0.0339` | `0.16` | OK |
| **1.000.000** | Busca Binária | Recursivo | `0.0946` | `1.25` | OK |
| **20.000.000** | Busca Simples | Iterativo | `5267.0283` | `0.17` | OK |
| **20.000.000** | Busca Simples | Recursivo | `-` | `-` | **CRASH (`RecursionError`)** |
| **20.000.000** | Busca Binária | Iterativo | `0.0597` | `0.16` | OK |
| **20.000.000** | Busca Binária | Recursivo | `0.0541` | `1.56` | OK |

---

## 3. Análise Técnica dos Resultados

### 3.1. Escalabilidade de Tempo: $O(n)$ vs. $O(\log n)$
* **A ilusão da escala pequena ($N = 100$):** Todas as abordagens respondem na casa de microssegundos (`0.0023 ms` a `0.0125 ms`), tornando a diferença imperceptível para o usuário final.
* **O impacto em grande escala ($N = 20.000.000$):**
  * A **Busca Simples Iterativa** precisa percorrer todos os 20 milhões de índices no pior caso, levando **`5.267,03 ms` (~5,27 segundos)**.
  * A **Busca Binária Iterativa** realiza no máximo $\lceil \log_2(20.000.000) \rceil = 25$ comparações, concluindo em **`0.0597 ms`** — uma velocidade **~88.225 vezes superior**.

### 3.2. Complexidade de Espaço e Custo da Recursão
* **Iteração mantém espaço constante $O(1)$:** Tanto na busca simples quanto na binária, o uso de memória permaneceu estável em **`0.16 KB` – `0.17 KB`** independentemente de a lista ter 950 ou 20 milhões de itens.
* **Recursão linear $O(n)$ é inviável em Python:** Como o Python não aplica *Tail Call Optimization* (otimização de chamada de cauda), cada passo recursivo empilha um novo *frame* na memória. Em $N = 950$, o consumo saltou para **`21.68 KB`** e o tempo ficou **~29x pior** que o loop (`6.49 ms` vs. `0.22 ms`). Em $N = 5.000$, a pilha estoura (`RecursionError`).
* **Recursão logarítmica $O(\log n)$ escala com segurança:** Mesmo com 20 milhões de elementos, a Busca Binária Recursiva empilha apenas ~25 chamadas, consumindo **`1.56 KB`** e mantendo tempo praticamente idêntico à versão iterativa (`0.0541 ms`).

---

## 4. Conclusões de Engenharia
1. **Escolha do algoritmo vence otimização de código:** Nenhum ajuste fino em um loop $O(n)$ supera a redução assintótica de um algoritmo $O(\log n)$ quando os dados crescem.
2. **Atenção à profundidade da pilha:** Algoritmos recursivos com profundidade linear ($O(n)$) devem ser convertidos para laços iterativos em linguagens sem TCO. Já recursões que dividem o problema pela metade ($O(\log n)$) são seguras mesmo para dezenas de milhões de registros.
3. **Pré-requisito de ordenação:** A Busca Binária exige que a estrutura já esteja ordenada. Caso seja necessário ordenar os dados antes da busca, o custo total passa a ser dominado pela ordenação ($O(n \log n)$).
