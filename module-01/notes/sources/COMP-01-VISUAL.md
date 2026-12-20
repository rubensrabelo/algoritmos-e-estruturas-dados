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
flowchart TD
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

[Clique aqui](../../python/binary_search.py) para ver o código em Python.


### Tempo de Execução e Notação Big O

A **notação Big O** é uma forma padrão de medir a velocidade e a eficiência de um algoritmo. Ela é essencial quando você usa códigos prontos de outras pessoas e precisa avaliar se aquela solução é realmente boa.

Pontos principais sobre o Big O:

* **Foco no crescimento, não no relógio:** O Big O não mede o tempo em segundos, mas sim como o **número de operações aumenta** à medida que a quantidade de dados cresce.
* **Taxas diferentes:** Algoritmos diferentes crescem em velocidades diferentes; saber disso evita que seu programa trave quando receber muitos dados.
* **Pior cenário:** A notação Big O sempre considera a pior hipótese possível (o máximo de passos que o algoritmo pode levar para terminar).

---

## Capítulo 03 — Recursão

### Conceitos Principais

* **Recursão:** É quando uma função chama a si mesma para resolver um problema grande dividindo-o em partes menores e idênticas.
* **Caso Base:** É a condição de parada que entrega uma resposta direta e impede que a função fique se chamando para sempre.
* **Caso Recursivo:** É a etapa em que a função reduz o problema atual e chama a si mesma novamente para continuar resolvendo.
* **Pilha de Chamadas (*Call Stack*):** É a lista de tarefas na memória onde o computador empilha as funções em execução para saber para onde voltar quando cada uma terminar.

#### Fluxo Geral da Recursão

```mermaid
flowchart TD
    A(["Início: Chama Função(entrada)"]) --> B{"É o Caso Base?"}
    B -- Sim --> C["Retorna resultado direto"]
    B -- Não --> D["Caso Recursivo: reduz o problema"]
    D --> E["Empilha chamada na Call Stack"]
    E --> F["Chama Função(entrada menor)"]
    F --> B
    C --> G["Desempilha e combina resultados"]
    G --> H(["Retorna resultado final"])
```

[Clique aqui](../../python/factorial.py) para ver o código em Python de forma recursiva.

### Vantagens e Custos da Pilha de Chamadas

Usar a pilha de chamadas é muito prático porque o computador gerencia automaticamente o progresso de cada etapa pendente para você, deixando o código mais limpo e fácil de ler.

Porém, existe um **custo de memória**: cada chamada empilhada ocupa um espaço na memória RAM. Se a pilha crescer demais por causa de muitas chamadas seguidas, a memória pode esgotar (causando o erro de *Stack Overflow*). Quando isso for um risco, você tem duas alternativas:

* **Reescrever usando loops:** Trocar a recursão por estruturas de repetição tradicionais (`for` ou `while`), economizando memória.
* **Usar *Tail Recursion* (Recursão de Cauda):** Estruturar a função para que a chamada recursiva seja a última instrução executada, permitindo que linguagens compatíveis reutilizem o mesmo espaço na pilha.

---

## Referência

* BHARGAVA, Aditya Y. *Entendendo Algoritmos: Um guia ilustrado para programadores e outros curiosos*.