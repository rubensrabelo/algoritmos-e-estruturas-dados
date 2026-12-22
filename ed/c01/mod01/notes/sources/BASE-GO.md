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

### Análise de Algoritmos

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

### Tipos de Análise

Para avaliar um algoritmo, usamos uma notação padrão que expressa como o tempo cresce de acordo com o volume de dados — é daí que surge a **análise assintótica**.

Ela se divide em três cenários:
1. **Pior caso:** Limite máximo de tempo que o algoritmo pode levar (situação mais desfavorável).
2. **Melhor caso:** Limite mínimo de tempo para concluir a tarefa (situação ideal).
3. **Caso médio:** Tempo típico esperado para a maioria das entradas reais.

### Notação Assintótica

#### Notação Big-O ($O$)

Estabelece um **teto máximo** para o tempo de execução de um algoritmo, indicado por $f(n) = O(g(n))$.

Em outras palavras, busca-se a **menor curva de referência** $g(n)$ que consiga conter o tempo do nosso algoritmo $f(n)$ sem ser ultrapassada.

**Definição formal:**
$$O(g(n)) = \{ f(n) \mid \text{existem constantes positivas } c \text{ e } n_0 \text{ tais que } 0 \le f(n) \le c \cdot g(n) \text{ para todo } n \ge n_0 \}$$

* **Ponto de corte ($n_0$):** É o tamanho mínimo da entrada a partir do qual o comportamento assintótico realmente importa.
* **Entradas pequenas ($n < n_0$):** São ignoradas na análise, pois oscilações iniciais não refletem a escala real do algoritmo.

```mermaid
---
config:
  theme: base
  themeVariables:
    xyChart:
      backgroundColor: "transparent"
      plotColorPalette: "#2563EB, #EA580C"
      xAxisLineColor: "#64748B"
      yAxisLineColor: "#64748B"
      xAxisLabelColor: "#64748B"
      yAxisLabelColor: "#64748B"
      titleColor: "#64748B"
---
xychart-beta
    title "Intuição Big-O"
    x-axis "Tamanho da entrada (n)" ["1", "2", "3", "4 (n₀)", "5", "6", "7", "8"]
    y-axis "Taxa de crescimento" 0 --> 45
    line "c·g(n)" [6, 10, 16, 22, 25, 29, 35, 44]
    line "f(n)" [12, 5, 26, 22, 14, 18, 25, 32]
```

#### Notação Big-Omega ($\Omega$)

Estabelece um **piso mínimo** para o tempo de execução de um algoritmo, indicado por $f(n) = \Omega(g(n))$.

Em outras palavras, buscamos a **maior curva de referência** $g(n)$ que consiga acompanhar o nosso algoritmo $f(n)$ por baixo, sem ultrapassá-lo quando a entrada cresce.

**Definição formal:**
$$\Omega(g(n)) = \{ f(n) \mid \text{existem constantes positivas } c \text{ e } n_0 \text{ tais que } 0 \le c \cdot g(n) \le f(n) \text{ para todo } n \ge n_0 \}$$

```mermaid
---
config:
  theme: base
  themeVariables:
    xyChart:
      backgroundColor: "transparent"
      plotColorPalette: "#2563EB, #EA580C"
      xAxisLineColor: "#64748B"
      yAxisLineColor: "#64748B"
      xAxisLabelColor: "#64748B"
      yAxisLabelColor: "#64748B"
      titleColor: "#64748B"
---
xychart-beta
    title "Intuição Big-Omega"
    x-axis "Tamanho da entrada (n)" ["1", "2", "3", "4 (n₀)", "5", "6", "7", "8"]
    y-axis "Taxa de crescimento" 0 --> 45
    line "c·g(n)" [4, 8, 13, 18, 21, 24, 28, 33]
    line "f(n)" [10, 4, 20, 18, 26, 31, 37, 44]
```

#### Notação Big-Theta ($\Theta$)

Estabelece um **limite exato** (*tight bound*) para o crescimento do algoritmo, representado por $f(n) = \Theta(g(n))$.

Quando o teto ($O$) e o piso ($\Omega$) convergem para a mesma ordem de grandeza, significa que o algoritmo evolui exatamente no mesmo ritmo da função de referência $g(n)$ — ficando contido entre dois múltiplos constantes dela.

**Definição formal:**
$$\Theta(g(n)) = \{ f(n) \mid \text{existem constantes positivas } c_1, c_2 \text{ e } n_0 \text{ tais que } 0 \le c_1 \cdot g(n) \le f(n) \le c_2 \cdot g(n) \text{ para todo } n \ge n_0 \}$$

```mermaid
---
config:
  theme: base
  themeVariables:
    xyChart:
      backgroundColor: "transparent"
      plotColorPalette: "#2563EB, #EA580C, #10B981"
      xAxisLineColor: "#64748B"
      yAxisLineColor: "#64748B"
      xAxisLabelColor: "#64748B"
      yAxisLabelColor: "#64748B"
      titleColor: "#64748B"
---
xychart-beta
    title "Intuição Big-Theta | Azul: c₂·g(n) · Laranja: f(n) · Verde: c₁·g(n)"
    x-axis "Tamanho da entrada (n)" ["1", "2", "3", "4 (n₀)", "5", "6", "7", "8"]
    y-axis "Taxa de crescimento" 0 --> 50
    line "c₂·g(n)" [8, 13, 19, 25, 31, 37, 43, 50]
    line "f(n)" [14, 5, 22, 20, 22, 27, 32, 38]
    line "c₁·g(n)" [4, 7, 11, 15, 18, 21, 24, 28]
```

> **Notas Importantes:**
> * **Notações ($O, \Omega, \Theta$) ≠ Casos (Melhor, Pior, Médio):** Limites matemáticos se aplicam a qualquer cenário de entrada.
> * **Foco no $O$:** Prioriza o teto de tempo ($O$); $\Omega$ é pouco útil sozinho e $\Theta$ vale quando $O$ e $\Omega$ coincidem.

### Por que "Análise Assintótica"?

Na matemática, **assíntota** é uma curva que se aproxima de outra no infinito. Usamos esse nome porque buscamos uma função de referência $g(n)$ que aproxime o comportamento do algoritmo $f(n)$ quando a entrada cresce ($n \to \infty$).


### Regras Práticas para Calcular a Complexidade

Para determinar o tempo de execução de um algoritmo sem precisar contar cada instrução manualmente, aplicamos cinco regras gerais:

1. **Laços simples (*Loops*):** Multiplique o tempo das instruções internas pelo número de repetições do laço.  
   *(Ex: um bloco constante rodando $n$ vezes resulta em $c \cdot n = O(n)$).*
2. **Laços aninhados (*Nested Loops*):** Analise de dentro para fora e multiplique o tamanho de todos os laços envolvidos.  
   *(Ex: dois laços de tamanho $n$ um dentro do outro resultam em $c \cdot n \cdot n = O(n^2)$).*
3. **Instruções consecutivas:** Some as complexidades de cada bloco executado em sequência e mantenha apenas o termo de maior grau.  
   *(Ex: $O(1) + O(n) + O(n^2) = O(n^2)$).*
4. **Condicionais (`if-then-else`):** No pior caso, considere o tempo do teste somado ao ramo mais demorado (`then` ou `else`, o que tiver maior complexidade).
5. **Complexidade logarítmica ($O(\log n)$):** Ocorre quando um algoritmo corta (ou multiplica) o tamanho do problema por uma fração constante a cada passo — geralmente pela metade — gastando tempo constante por etapa (como na **busca binária**).

> **Nota de Estudo:**
> * Revisar **somatórios** (PA, PG e série harmônica) e **propriedades de logaritmos** — são a base matemática para calcular a complexidade de laços e algoritmos recursivos.

### Teorema Mestre (Divisão e Conquista)

Algoritmos de **Divisão e Conquista** quebram um problema de tamanho $n$ em $a$ subproblemas de tamanho $n/b$, e depois realizam um trabalho extra de combinação. Sua equação de tempo segue o padrão:

$$T(n) = aT\left(\frac{n}{b}\right) + \Theta(n^k \log^p n)$$

Onde:
* $a \ge 1$ (número de subproblemas)
* $b > 1$ (fator de redução da entrada)
* $k \ge 0$ e $p$ é um número real (custo para dividir e combinar os resultados)

Comparamos o ritmo de multiplicação dos subproblemas ($\log_b a$) com o custo da combinação ($k$):

1. **Se $\log_b a > k$** *(o custo de gerar subproblemas domina)*:
   $$T(n) = \Theta\left(n^{\log_b a}\right)$$

2. **Se $\log_b a = k$** *(os custos se equilibram)*:
   * **Se $p > -1$:** $T(n) = \Theta\left(n^k \log^{p+1} n\right)$
   * **Se $p = -1$:** $T(n) = \Theta\left(n^k \log \log n\right)$
   * **Se $p < -1$:** $T(n) = \Theta\left(n^k\right)$

3. **Se $\log_b a < k$** *(o custo de combinar os resultados domina)*:
   * **Se $p \ge 0$:** $T(n) = \Theta\left(n^k \log^p n\right)$
   * **Se $p < 0$:** $T(n) = O\left(n^k\right)$

### Teorema Mestre para Subtração e Conquista

Algoritmos de **Subtração e Conquista** reduzem o tamanho da entrada por uma constante $b$ a cada passo recursivo:

$$T(n) = aT(n - b) + f(n)$$

Onde $a > 0$ (chamadas recursivas), $b > 0$ (redução da entrada) e $f(n) \in O(n^k)$ com $k \ge 0$ (custo local). A complexidade depende apenas de **$a$**:

| Condição | Complexidade $T(n)$ | Exemplo / Comportamento |
| :--- | :--- | :--- |
| **$a < 1$** | $O(n^k)$ | Domina apenas o custo local $f(n)$. |
| **$a = 1$** | $O(n^{k+1})$ | Árvore de altura linear ($n/b$) com 1 chamada por nível *(ex: Busca Linear)*. |
| **$a > 1$** | $O\left(n^k \cdot a^{\frac{n}{b}}\right)$ | Crescimento exponencial de chamadas *(ex: Torre de Hanói $\rightarrow O(2^n)$)*. |


### Variante: Divisão Assimétrica

Quando um algoritmo de **Divisão e Conquista** quebra a entrada em duas partes desiguais com custo linear de combinação:

$$T(n) = T(\alpha n) + T((1 - \alpha)n) + \beta n$$

Onde $0 < \alpha < 1$ e $\beta > 0$ são constantes.

* **Complexidade:** $T(n) = O(n \log n)$ — mesmo com divisões muito desbalanceadas (como $1\%$ e $99\%$), o tempo continua linearítmico desde que $\alpha$ seja constante.

### Método de Chutar e Confirmar (*Guessing and Confirming*)

Usado quando uma recorrência não se encaixa em nenhum Teorema Mestre. A ideia é **estimar uma solução** $g(n)$ e **validá-la por indução matemática**, ajustando o palpite até que ele passe nos dois testes de limite:

1. **Teto ($O$):** Provar que $T(n) \le c \cdot g(n)$ — se falhar, o chute é **pequeno demais** e precisa aumentar.
2. **Piso ($\Omega$):** Provar que $T(n) \ge k \cdot g(n)$ — se falhar, o chute é **grande demais** e precisa diminuir.

Quando a mesma função $g(n)$ passa nos dois testes (para constantes positivas $c$ e $k$), encontramos o limite exato **$T(n) = \Theta(g(n))$**.

### Análise Amortizada (*Amortized Analysis*)

Calcula o **custo médio por operação** ao longo de uma **sequência**, diluindo o peso de operações raras e caras entre várias baratas (ex.: ordenar um vetor em $O(n \log n)$ uma vez para fazer $n$ consultas em $O(1)$ gera custo amortizado de $O(\log n)$).

* **Objetivo:** Evitar o pessimismo do pior caso isolado quando uma operação cara facilita todas as seguintes.
* **Diferença do Caso Médio:** Avalia o **pior caso da sequência inteira** de forma determinística (sem usar probabilidade nem supor entradas favoráveis).

---

## Capítulo 02 — Recursão e Backtracking

A **recursão** ocorre quando uma função chama a si mesma para resolver subtarefas menores de um problema maior.

### Estrutura da Função Recursiva
* **Caso Base:** É a condição de parada em que a função resolve a tarefa diretamente, sem precisar se chamar novamente.
* **Caso Recursivo:** É a etapa em que a função chama a si mesma para resolver uma subtarefa reduzida até alcançar o caso base.

### Comportamento na Memória e Legibilidade
* **Custo de Memória:** Cada nova chamada cria uma cópia independente das variáveis da função na memória (pilha de chamadas), que só é liberada quando a execução retorna um resultado.
* **Leitura vs. Rastreamento:** Embora o código recursivo pareça curto e simples, visualizar e rastrear o fluxo completo de execução exige mais atenção e tempo.

```mermaid
flowchart LR
    Main["main()"] --> F4["4!"]
    F4 -- "chama" --> F3["4 * 3!"]
    F3 -- "chama" --> F2["3 * 2!"]
    F2 -- "chama" --> F1["2 * 1!"]
    F1 -- "caso base" --> F0["1"]

    F0 -- "retorna 1" --> F1
    F1 -- "2 * 1 = 2" --> F2
    F2 -- "3 * 2 = 6" --> F3
    F3 -- "4 * 6 = 24" --> F4
    F4 -- "retorna 24" --> Main
```

### Recursão vs. Iteração

A escolha entre recursão e iteração depende do problema: a **recursão** espelha melhor a lógica de problemas complexos, mas tem custo extra de memória na pilha (*stack frame*) a cada chamada.

| Critério | Recursão | Iteração |
| :--- | :--- | :--- |
| **Condição de parada** | Quando atinge o **caso base**. | Quando a **condição do laço** se torna falsa. |
| **Uso de memória** | Exige espaço extra na pilha (*stack*) a cada chamada. | **Não** exige espaço extra a cada repetição. |
| **Erro de loop infinito** | Estoura a memória (*Stack Overflow*). | Roda indefinidamente sem travar por falta de memória. |
| **Clareza da solução** | Mais natural e simples para problemas complexos. | Nem sempre é óbvia ou direta de escrever. |

[Clique aqui](../../code/go/recursion/sorted.go) para visualizar um exemplo

### Backtracking

### Backtracking (Retrocesso)

O **Backtracking** é uma forma refinada de força bruta que usa recursão para buscar soluções de maneira sistemática, descartando caminhos inválidos cedo (**poda / pruning**).

* **Como funciona:** Você escolhe uma opção disponível e avança recursivamente. Se o caminho levar a um beco sem saída, você volta (*backtrack*) apenas até o ponto de decisão anterior mais recente e testa a próxima alternativa.
* **Árvore de Decisão:** O estado inicial é a raiz e a solução desejada é uma das folhas. Ao eliminar escolhas obviamente inviáveis em cada nó, evita-se testar todas as combinações possíveis.
* **Quando não há solução:** Se o algoritmo recuar até o estado inicial e esgotar todas as alternativas, o problema não possui solução viável.
* **Aplicações comuns:** Geração de strings binárias ($2^n$), permutações ($n!$), combinações e strings $k$-árias ($k^n$).

```mermaid
flowchart LR
    Start["Estado Inicial"] --> Choice["Escolher opção"]
    Choice --> CheckOpt{"Há opções?"}
    
    CheckOpt -- "Não" --> Back["Retroceder (Backtrack)"]
    Back --> Root{"Chegou ao início?"}
    Root -- "Não" --> Choice
    Root -- "Sim" --> NoSol["Sem Solução"]

    CheckOpt -- "Sim" --> Valid{"Caminho válido?"}
    Valid -- "Não (Poda)" --> Choice
    Valid -- "Sim" --> Goal{"É solução final?"}
    Goal -- "Não" --> Choice
    Goal -- "Sim" --> End["Imprimir Solução"]
```

[Clique aqui](../../code/go/backtracking/connected_cells.go) para visualizar um exemplo

---

## Referência

N. Karumanchi. *Data Structures and Algorithmic Thinking with Go: Data Structure and Algorithmic Puzzles*. 