# Módulo 01 — Fundamentos, Análise Assintótica e Recursão

## Capítulo 01 — Introdução a Algoritmos

**Questão 1.1**

$\log_{2}{128} = 7$

O número máximo de etapas para encontrar o nome desejado seria **7**.

**Questão 1.2**

Dobrando o tamanho da lista, ela passa de 128 para 256 elementos. Logo:

$\log_{2}{256} = 8$

Portanto, o número máximo de etapas será **8**.

**Questão 1.3**
$O(\log n)$ — A agenda está ordenada alfabeticamente por nome, permitindo o uso de pesquisa binária.

**Questão 1.4**
$O(n)$ — A agenda não está ordenada por número de telefone, exigindo uma pesquisa simples por todos os registros.

**Questão 1.5**
$O(n)$ — É necessário percorrer todos os $n$ elementos da agenda para ler cada número.

**Questão 1.6**
$O(n)$ — Embora leia apenas uma fração dos registros (nomes com A), a notação Big O desconsidera constantes multiplicativas ($O(\frac{1}{26}n) \rightarrow O(n)$).

---

## Capítulo 03 — Recursão

**Questão 3.1**

Com base na pilha de chamadas, podemos identificar que:

1. A função `sauda` foi chamada primeiro com o parâmetro `nome = "maggie"`.
2. Durante sua execução, `sauda` chamou a função `sauda2`, também passando `nome = "maggie"`.
3. A função `sauda` está pausada (suspensa), aguardando a conclusão de `sauda2`.
4. A função `sauda2` está no topo da pilha (em execução) e será concluída e desempilhada primeiro, devolvendo o controle para que `sauda` finalize.

**Questão 3.2**

Como a memória é finita e nenhuma chamada chega a um caso base para ser desempilhada, a pilha continua crescendo até esgotar sua capacidade. Quando isso ocorre, acontece um **estouro de pilha (*Stack Overflow*)** e o programa é encerrado com erro (como o `RecursionError` em Python).


---

## Referência

* BHARGAVA, Aditya Y. *Entendendo Algoritmos: Um guia ilustrado para programadores e outros curiosos*.