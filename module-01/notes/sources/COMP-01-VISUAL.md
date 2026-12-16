# Capítulo 01 — Introdução a Algoritmos

## O que é um Algoritmo?

Na prática, um algoritmo é uma receita com um número limitado e claro de passos lógicos para resolver um problema ou concluir uma tarefa no computador.

## O Problema de Busca: Linear vs. Binária

Ao procurar um item em uma lista de dados, a estratégia usada define o quão rápido você terá a resposta conforme a lista cresce:

* **Busca Simples (Linear) — $O(n)$:** Olha item por item, do começo ao fim. No pior cenário (quando o item está por último ou não existe), é preciso checar toda a lista.
* **Busca Binária — $O(\log n)$:** Só funciona se a **lista já estiver ordenada**. Em vez de checar um por um, ela olha o item bem do meio e elimina metade das opções a cada tentativa.
* **Resultado:** Devolve a posição (índice) onde o item está ou `None`/`nil` (se o item não estiver na lista).

### Passo a Passo da Busca Binária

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


## Tempo de Execução e Notação Big O

A **notação Big O** é uma forma padrão de medir a velocidade e a eficiência de um algoritmo. Ela é essencial quando você usa códigos prontos de outras pessoas e precisa avaliar se aquela solução é realmente boa.

Pontos principais sobre o Big O:

* **Foco no crescimento, não no relógio:** O Big O não mede o tempo em segundos, mas sim como o **número de operações aumenta** à medida que a quantidade de dados cresce.
* **Taxas diferentes:** Algoritmos diferentes crescem em velocidades diferentes; saber disso evita que seu programa trave quando receber muitos dados.
* **Pior cenário:** A notação Big O sempre considera a pior hipótese possível (o máximo de passos que o algoritmo pode levar para terminar).

---

## Referência

* BHARGAVA, Aditya Y. *Entendendo Algoritmos: Um guia ilustrado para programadores e outros curiosos*. Cap. 1.
