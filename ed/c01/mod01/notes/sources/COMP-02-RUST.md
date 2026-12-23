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

## Capítulo 2 - Introdução a estruturas de dados e algoritmos em Rust

--- 

## Referências

Evan Pradipta Hardinatha et al. *Modern Data Structures and Algorithms in Rust*.