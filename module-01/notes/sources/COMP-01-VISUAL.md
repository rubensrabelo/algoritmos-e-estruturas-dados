# Capítulo 01 — Introdução a Algoritmos

## O que é um Algoritmo?
De forma prática, um algoritmo é uma sequência finita e bem definida de passos lógicos criados para resolver um problema ou executar uma tarefa computacional.

---

## O Problema de Busca: Linear vs. Binária

Quando precisamos localizar um item em uma coleção de dados, a estratégia escolhida impacta diretamente o tempo de resposta conforme o volume de dados cresce:

* **Busca Simples (Linear) — $O(n)$:** Verifica elemento por elemento, do início ao fim. No pior caso (item no final ou inexistente), exige percorrer toda a entrada.
* **Busca Binária — $O(\log n)$:** Exige que a **entrada esteja previamente ordenada**. Em vez de testar um por um, o algoritmo avalia o elemento central e descarta metade do espaço de busca a cada iteração.
  * **Saída:** Retorna o índice (localização) do elemento encontrado ou `None`/`nil` (caso não exista na lista).

### Fluxo da Busca Binária Passo a Passo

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

[Clique aqui](../../python/pesquisa_binaria.py) para visualizar o código em Python.

## Tempo de Execução

## Notação Big O

---

## Referência
* BHARGAVA, Aditya Y. *Entendendo Algoritmos: Um guia ilustrado para programadores e outros curiosos*. Cap. 1.
