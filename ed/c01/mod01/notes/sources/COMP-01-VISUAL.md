# Módulo 01 — Fundamentos, Análise Assintótica e Recursão

## Capítulo 01 — Introdução a Algoritmos

### O que é um Algoritmo?

Na prática, um algoritmo é uma receita com um número limitado e claro de passos lógicos para resolver um problema ou concluir uma tarefa no computador.

### O Problema de Busca: Linear vs. Binária

Ao procurar um item em uma lista de dados, a estratégia usada define o quão rápido você terá a resposta conforme a lista cresce:

* **Busca Simples (Linear) — $O(n)$:** Olha item por item, do começo ao fim. No pior cenário (quando o item está por último ou não existe), é preciso checar toda a lista.
* **Busca Binária — $O(\log n)$:** Só funciona se a **lista já estiver ordenada**. Em vez de checar um por um, ela olha o item bem do meio e elimina metade das opções a cada tentativa.
* **Resultado:** Devolve a posição (índice) onde o item está ou `None`/`nil` (se o item não estiver na lista).

#### Passo a Passo da Busca Binária

```mermaid
flowchart LR
    A(["Início: Lista Ordenada + Alvo"]) --> B["Define baixo = 0 e alto = len - 1"]
    B --> C{"baixo <= alto?"}
    C -- Não --> D(["Retorna None / Não encontrado"])
    C -- Sim --> E["Calcula meio = (baixo + alto) / 2"]
    E --> F{"lista no índice meio == alvo?"}
    F -- Sim --> G(["Retorna índice meio"])
    F -- Não --> H{"lista no índice meio < alvo?"}
    H -- Sim --> I["Descarta metade esquerda: baixo = meio + 1"]
    H -- Não --> J["Descarta metade direita: alto = meio - 1"]
    I --> C
    J --> C
```

[Clique aqui](../../code/python/binary_search.py) para ver o código em Python.


### Tempo de Execução e Notação Big O

A **notação Big O** é uma forma padrão de expressar a eficiência e o crescimento de custo de um algoritmo. Ela é essencial quando você utiliza códigos prontos de terceiros e precisa avaliar se aquela solução realmente escala bem.

Pontos principais sobre a notação Big O:

* **Foco no crescimento, não no relógio:** O Big O não mede o tempo exato em segundos, mas sim como o **número de operações aumenta** à medida que o volume de dados cresce.
* **Taxas de crescimento diferentes:** Algoritmos distintos escalam em velocidades diferentes; compreender isso evita gargalos e travamentos quando o sistema recebe grandes volumes de entrada.
* **Garantia do pior cenário:** A notação Big O sempre considera a pior hipótese possível — o limite máximo de passos que o algoritmo pode levar para concluir a execução.

---

## Capítulo 03 — Recursão

### Conceitos Principais

* **Recursão:** É quando uma função chama a si mesma para resolver um problema grande dividindo-o em partes menores e idênticas.
* **Caso Base:** É a condição de parada que entrega uma resposta direta e impede que a função fique se chamando para sempre.
* **Caso Recursivo:** É a etapa em que a função reduz o problema atual e chama a si mesma novamente para continuar resolvendo.
* **Pilha de Chamadas (*Call Stack*):** É a lista de tarefas na memória onde o computador empilha as funções em execução para saber para onde voltar quando cada uma terminar.

#### Fluxo Geral da Recursão

```mermaid
flowchart LR
    A(["Início: Chama Função(entrada)"]) --> B{"É o Caso Base?"}
    B -- Sim --> C["Retorna resultado direto"]
    B -- Não --> D["Caso Recursivo: reduz o problema"]
    D --> E["Empilha chamada na Call Stack"]
    E --> F["Chama Função(entrada menor)"]
    F --> B
    C --> G["Desempilha e combina resultados"]
    G --> H(["Retorna resultado final"])
```

[Clique aqui](../../code/python/factorial.py) para ver o código em Python de forma recursiva.

### Vantagens e Custos da Pilha de Chamadas

Usar a pilha de chamadas é muito prático porque o computador gerencia automaticamente o progresso de cada etapa pendente para você, deixando o código mais limpo e fácil de ler.

Porém, existe um **custo de memória**: cada chamada empilhada ocupa um espaço na memória RAM. Se a pilha crescer demais por causa de muitas chamadas seguidas, a memória pode esgotar (causando o erro de *Stack Overflow*). Quando isso for um risco, você tem duas alternativas:

* **Reescrever usando loops:** Trocar a recursão por estruturas de repetição tradicionais (`for` ou `while`), economizando memória.
* **Usar *Tail Recursion* (Recursão de Cauda):** Estruturar a função para que a chamada recursiva seja a última instrução executada, permitindo que linguagens compatíveis reutilizem o mesmo espaço na pilha.

---

## Experimento Prático — Benchmark (Big O e Recursão)

A partir dos exemplos do livro, criei este experimento prático para exercitar o raciocínio sobre os **Capítulos 01 e 03**, comparando **Busca Simples vs. Busca Binária** (iterativa e recursiva) em até 20 milhões de itens.

* **Objetivo:** Observar na prática a diferença de escala ($O(n)$ vs. $O(\log n)$) no tempo de execução (ms) e o peso real da *Call Stack* (KB) para decidir quando usar recursão ou iteração.
* **Resumo:** Em 20 milhões de registros, a busca binária resolve em `0,05 ms` contra `5,26 s` da busca simples. Na memória, a recursão linear ($O(n)$) estoura a pilha do Python (`RecursionError`) já em 5.000 itens, enquanto a recursão logarítmica ($O(\log n)$) consome apenas `1,56 KB` e empata com o loop.
* **Evolução futura:** Como próximos passos (não implementados agora), pretendo exportar os resultados para **CSV** — exercitando a persistência de dados para comparações futuras com outras estruturas — e gerar **gráficos** para tornar a interpretação visual.

* [Código em Python](../../code/python/benchmark_search.py) | [Relatório completo](../../reports/REP-COMP-01.md)



---

## Referência

* BHARGAVA, Aditya Y. *Entendendo Algoritmos: Um guia ilustrado para programadores e outros curiosos*.
