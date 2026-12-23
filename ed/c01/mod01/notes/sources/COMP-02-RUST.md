# Módulo 01 — Fundamentos, Análise Assintótica e Recursão

## Capítulo 1 — O Papel dos Algoritmos no Software Moderno

Este capítulo apresenta a base histórica, técnica e ética dos algoritmos e estruturas de dados, preparando o terreno para implementações eficientes e seguras usando **Rust**.

### A Evolução dos Algoritmos
* **Origens:** Começou com métodos aritméticos e geométricos antigos (babilônios, egípcios), o algoritmo de Euclides (MDC) e a sistematização de equações por Al-Khwarizmi no século IX.
* **Formalização:** No século XX, Alan Turing criou a Máquina de Turing, estabelecendo a base teórica da computação moderna.
* **Complexidade:** Com o aumento do volume de dados e limites de hardware, surgiu a análise assintótica e a **Notação Big O** para medir eficiência de tempo e espaço.
* **Paradigmas e Especialização:** Surgiram abordagens como Divisão e Conquista (*Merge Sort*), Recursão, Algoritmos Gulosos e Programação Dinâmica, além de ramos voltados para criptografia, otimização e IA.
* **Era Moderna e Futuro:** O foco atual está em algoritmos paralelos e distribuídos (multi-core, GPUs, nuvem), com a computação quântica (ex.: algoritmo de Shor) apontando como próxima fronteira.

### Algoritmos no Desenvolvimento de Software Moderno
* **Base dos Sistemas:** Estão em todas as camadas do software — da gerência de memória no sistema operacional até buscas em bancos (busca binária, hash), compressão (Huffman, LZ77) e segurança (RSA, AES).
* **Trade-offs e Hardware:** Projetar algoritmos exige equilibrar tempo de execução e uso de memória conforme o ambiente (sistemas embarcados com pouca RAM vs. processamento distribuído em nuvem).
* **Bibliotecas Padrão vs. Fundamentos:** Bibliotecas (como a `std` do Rust com `sort` e `iter::sum`) aceleram o desenvolvimento, mas entender como funcionam por baixo dos panos é indispensável para escalar sistemas, lidar com Big Data (MapReduce, Spark) e evitar falhas de segurança.

### A Relação entre Algoritmos e Estruturas de Dados
* **Dependência Mútua:** A estrutura de dados escolhida dita a eficiência do algoritmo. Uma tabela hash oferece busca em tempo constante médio, enquanto uma árvore binária balanceada garante tempo logarítmico e dados ordenados.
* **Exemplos Clássicos:** O algoritmo de Dijkstra depende de filas de prioridade (heaps) para ser rápido; o de Kruskal usa conjuntos disjuntos (*disjoint-set*).
* **Custo de Escolhas Ruins:** Escolher a estrutura errada gera gargalos graves, como concatenar strings repetidamente sem *string builders* ("algoritmo de Schlemiel, o Pintor") ou usar listas encadeadas onde há acesso aleatório frequente.

### Considerações Éticas no Design de Algoritmos
* **Viés e Justiça:** Dados históricos enviesados fazem algoritmos perpetuarem discriminações em áreas críticas como recrutamento, crédito e justiça criminal.
* **Transparência e Privacidade:** Modelos complexos exigem explicabilidade (XAI) e auditoria, além de técnicas de proteção de dados como criptografia, anonimização e privacidade diferencial.
* **Sustentabilidade (Green Computing):** Algoritmos pesados (como modelos de IA) consomem muita energia; técnicas como poda (*pruning*), quantização e código eficiente reduzem a pegada ambiental.

### Conclusão e Prática em Rust
* O livro recomenda consolidar a teoria implementando algoritmos clássicos e modernos em **Rust**, aproveitando seu controle explícito de memória, *ownership*, *pattern matching* e recursos de concorrência segura para escrever código rápido, confiável e seguro.

---

## Capítulo 2 — Introdução a Estruturas de Dados e Algoritmos em Rust

Este capítulo explora os diferenciais técnicos do Rust, as estruturas de dados essenciais, os principais paradigmas algorítmicos e o fluxo prático de desenvolvimento, testes e qualidade de código na linguagem.

### Por que Rust para Estruturas de Dados e Algoritmos?
* **Segurança de Memória sem Garbage Collector:** Garantida em tempo de compilação pelos modelos de **Ownership** (cada dado possui um único dono e é liberado ao sair de escopo) e **Borrowing** (regras rígidas de referência), eliminando *use-after-free* e *dangling pointers* sem pausas de execução.
* **Performance (*Zero-Cost Abstractions*):** Recursos de alto nível — como iteradores, *closures* e *smart pointers* — são compilados com a mesma eficiência de código manual em C/C++, sem custo adicional em tempo de execução.
* **Concorrência Segura:** As *traits* **`Send`** (transferência segura de posse entre *threads*) e **`Sync`** (compartilhamento seguro de referências) evitam *data races* em tempo de compilação.
* **Ecossistema e Tooling:** O **Cargo** unifica compilação, gerenciamento de dependências, testes e documentação, enquanto o **crates.io** fornece bibliotecas maduras prontas para uso.

### Visão Geral das Estruturas de Dados Essenciais
* **Arrays (`[T; N]`):** Coleções contíguas de tamanho fixo com acesso direto em tempo constante $O(1)$. Ideais quando a quantidade de elementos é conhecida e imutável.
* **Vectors (`Vec<T>`):** Coleções dinâmicas que crescem ou encolhem conforme necessário. Oferecem inserção no fim em tempo constante amortizado, mas podem exigir realocação de memória ao redimensionar.
* **Listas Encadeadas (`std::collections::LinkedList`):** Nós ligados por referências. Garantem inserção e remoção rápidas sem deslocar elementos, mas têm acesso lento em tempo linear $O(n)$ por exigirem percorrer a lista.
* **Tabelas Hash (`std::collections::HashMap<K, V>`):** Armazenam pares chave-valor usando funções de hash para acesso, inserção e remoção quase instantâneos no caso médio (essenciais para caches e indexação).
* **Árvores Binárias (`struct` + `Option<Box<Node>>`):** Estruturas hierárquicas que permitem percursos (*in-order*, *pre-order*, *post-order*) e buscas em tempo logarítmico $O(\log n)$ quando balanceadas (ex.: AVL, Rubro-Negra).
* **Grafos:** Modelam relações entre entidades, geralmente representados em Rust por matrizes ou listas de adjacência (`Vec<Vec<usize>>`), servindo de base para buscas (DFS, BFS) e caminhos mínimos.

### Paradigmas Algorítmicos e Implementação em Rust
* **Divisão e Conquista:** Quebra o problema em subproblemas menores e combina as soluções (ex.: *Merge Sort*, *Quicksort*). Beneficia-se da recursão e de métodos de *slices* como `split_at`, que evitam acessos fora dos limites.
* **Programação Dinâmica (DP):** Resolve subproblemas sobrepostos armazenando resultados intermediários (*memoization*/tabelas) para evitar recálculos (ex.: Problema da Mochila). Utiliza `Vec` e `HashMap` com segurança garantida pelo *ownership*.
* **Algoritmos Gulosos (*Greedy*):** Fazem a escolha localmente ótima a cada passo buscando o ótimo global (ex.: Kruskal e Prim). O *pattern matching* (`match`) e a imutabilidade padrão do Rust tornam as decisões claras e previsíveis.
* **Backtracking:** Explora sistematicamente o espaço de soluções e abandona caminhos inválidos (ex.: *N-Queens*, *Subset Sum*). Usa `if let`, `match` e recursão mantendo estados sempre válidos pela checagem de empréstimos.

### Primeiros Passos com Rust e Algoritmos
* **Ambiente e Projeto:** Instalação via toolchain oficial e criação de projetos com `cargo new nome_projeto`, gerenciando bibliotecas externas (*crates*) pelo arquivo `Cargo.toml`.
* **Sintaxe e Controle de Erros:** Uso explícito de `Result` e `Option` para tratamento seguro de falhas, além de módulos e *pattern matching* para organizar a lógica.
* **Testes e Benchmarks:** Testes unitários nativos com `#[test]` e `assert_eq!`, aliados à *crate* **`criterion`** para medir tempo de execução e performance com precisão.
* **Documentação e Qualidade:** Comentários `///` geram documentação HTML via Cargo; **`rustfmt`** padroniza a formatação e **`clippy`** atua como *linter* apontando melhorias de código.

### Conclusão e Prática
* O capítulo encerra incentivando a fixação por meio de exercícios práticos em Rust focados em *ownership*, comparação entre *arrays* e *vectors*, tratamento de colisões em *hash maps*, programação dinâmica e estruturas concorrentes.


--- 

## Referências

Evan Pradipta Hardinatha et al. *Modern Data Structures and Algorithms in Rust*.