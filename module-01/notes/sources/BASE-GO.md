# Módulo 01 — Fundamentos, Análise Assintótica e Recursão

## Capítulo 0 — Organização dos Capítulos

Para dominar qualquer estrutura de dados, é necessário compreender três pilares fundamentais:

1. **Disposição na memória:** Como os dados são organizados e armazenados fisicamente na memória do computador.
2. **Operações e algoritmos:** Como os algoritmos manipulam, acessam e transformam as informações dentro dessa estrutura.
3. **Características de desempenho:** Qual é o comportamento de eficiência da estrutura em diferentes cenários, permitindo escolher a opção mais adequada para cada problema.

O objetivo central desses três pontos é deixar claro que **não existe "bala de prata" em estruturas de dados**. Escolher a estrutura certa exige avaliar os *trade-offs* (vantagens e desvantagens) de cada abordagem para a tarefa específica em questão.

---

## Capítulo 01 - Introdução

### Estrutura de Dados

Uma **Estrutura de Dados (DS)** é um formato específico para armazenar e organizar dados na memória de forma eficiente, facilitando sua manipulação na resolução de problemas. 

Elas se dividem em dois tipos:
1. **Lineares:** Elementos acessados em sequência lógica (não precisam estar contíguos na memória).
2. **Não Lineares:** Elementos organizados de forma hierárquica ou em rede, sem sequência única.

### Tipos Abstratos de Dados (ADTs)

Um **ADT** define um contrato de operações comuns entre estruturas, abstraindo a implementação para simplificar problemas. É composto por duas partes:
1. **Declaração dos dados**
2. **Declaração das operações**

### Algoritmo

**`O que é?`** Uma sequência finita de passos claros e sem ambiguidade para resolver um problema.

Para avaliar a qualidade de um algoritmo, observamos dois critérios principais:
1. **Correção:** Ele resolve o problema e termina em um número finito de passos?
2. **Eficiência:** Quantos recursos ele consome para rodar?

## Análise de Algoritmos

**`Por quê?`** Ajuda a escolher o algoritmo mais vantajoso (que gasta menos tempo e memória) para resolver um problema.

**Objetivo:** Prever o desempenho de diferentes soluções para guiar nossas decisões de projeto, comparando tempo de execução, consumo de memória e esforço de desenvolvimento.

Na teoria, estimamos os recursos que um algoritmo consome para entradas de qualquer tamanho. Como lidamos com volumes de dados muito grandes, usamos a **análise assintótica** para observar o comportamento do algoritmo em escala.

Medimos essa eficiência relacionando o **tamanho da entrada ($n$)** com duas métricas:
* **Complexidade de Tempo:** Quantidade de passos para concluir a execução.
* **Complexidade de Espaço:** Volume de memória consumido durante o processo.


### Tempo de Execução e Comparação

**`O que é Análise de Tempo de Execução?`** É o processo de medir como o tempo de processamento cresce conforme o tamanho da entrada aumenta.

**`Como Comparar Algoritmos?`** Expressamos o tempo de execução como uma função do tamanho da entrada, $f(n)$, e comparamos essas funções. Isso garante uma análise justa, independente do hardware ou do estilo de código.

**`Taxa de Crescimento (Rate of Growth):`** É a velocidade com que o tempo de execução aumenta conforme a entrada cresce.


### Taxas de Crescimento Comuns

| Complexidade | Nome | Descrição |
| :--- | :--- | :--- |
| $O(1)$ | Constante | O tempo não muda, independentemente do tamanho da entrada. |
| $O(\log n)$ | Logarítmica | O tempo cresce bem devagar, cortando o problema pela metade a cada passo. |
| $O(n)$ | Linear | O tempo cresce na mesma proporção que o tamanho da entrada. |
| $O(n \log n)$ | Linearítmica | Combina crescimento linear com divisões logarítmicas (comum em ordenações eficientes). |
| $O(n^2)$ | Quadrática | O tempo cresce proporcionalmente ao quadrado da entrada (comum em laços aninhados). |
| $O(2^n)$ | Exponencial | O tempo dobra a cada novo elemento adicionado na entrada. |
| $O(n!)$ | Fatorial | O tempo explode rapidamente, testando todas as combinações possíveis. |

```mermaid
flowchart LR
    subgraph Crescimento ["Menor tempo ➔ Maior tempo (Crescimento)"]
        direction LR
        A["O(1)<br>Constante"] --> B["O(log n)<br>Logarítmica"]
        B --> C["O(n)<br>Linear"]
        C --> D["O(n log n)<br>Linearítmica"]
        D --> E["O(n²)<br>Quadrática"]
        E --> F["O(2ⁿ)<br>Exponencial"]
        F --> G["O(n!)<br>Fatorial"]
    end
```


---

## Referência

N. Karumanchi. *Data Structures and Algorithmic Thinking with Go: Data Structure and Algorithmic Puzzles*. 