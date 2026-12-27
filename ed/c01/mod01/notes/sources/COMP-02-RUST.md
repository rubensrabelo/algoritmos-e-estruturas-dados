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

## Capítulo 3 — Fundamentos da Programação em Rust para Algoritmos

Este capítulo aprofunda os pilares da linguagem **Rust** essenciais para projetar algoritmos eficientes, seguros e escaláveis: modelo de propriedade, sistema de tipos, iteradores com programação funcional e concorrência.

### Modelo de Ownership (Propriedade) em Rust

* **Regra da Posse Única:** Todo valor em Rust pertence a uma única variável (*owner*) e é desalocado automaticamente quando ela sai de escopo, eliminando vazamentos de memória e pausas de *Garbage Collector*.
* **Semântica de Movimento (*Move*):** Ao atribuir ou passar um valor não-copiável (como `String`) para outra variável ou função, a posse é transferida e a variável original torna-se inválida em tempo de compilação, prevenindo modificações simultâneas.
* **Empréstimo (*Borrowing*):** Permite acessar dados sem tomar posse por meio de referências imutáveis (`&T`, múltiplas leituras simultâneas) ou mutáveis (`&mut T`, acesso exclusivo de leitura e escrita, sem nenhuma outra referência ativa ao mesmo tempo).
* **Anotações de *Lifetime*:** Garantem em tempo de compilação que nenhuma referência sobreviva mais tempo do que o dado ao qual aponta, evitando *dangling references*.
* **Impacto em Algoritmos:** Evita cópias desnecessárias em grandes volumes de dados e exige planejamento em algoritmos recursivos e estruturas baseadas em nós (como listas encadeadas e árvores), onde `Rc<T>` (contagem de referências) e `RefCell<T>` (mutabilidade interna) permitem posse compartilhada segura.

### Sistema de Tipos e Seu Papel nos Algoritmos

* **Tipagem Estática e Inferência:** Os tipos são verificados em tempo de compilação, bloqueando falhas antes da execução e permitindo otimizações específicas por tipo, enquanto a inferência (ex.: `let x = 10;`) reduz verbosidade sem perder segurança.
* **Genéricos e *Traits*:** Permitem escrever algoritmos reutilizáveis para múltiplos tipos sem perda de performance. *Traits* funcionam como interfaces que restringem comportamentos exigidos (ex.: exigir `T: Ord` para ordenação ou `T: PartialEq` para busca).
* **Tratamento Explícito de Erros:** Os tipos `Result<T, E>` e `Option<T>`, combinados com *pattern matching* (`match`), obrigam o tratamento de casos de borda e entradas inesperadas sem *crashes* silenciosos.

### Iteradores e Programação Funcional

* **A *Trait* `Iterator`:** Baseada no método `next()`, que retorna `Some(item)` enquanto houver elementos ou `None` ao final da sequência.
* **Avaliação Preguiçosa (*Lazy Evaluation*):** Operações encadeadas (como `.filter()`, `.map()`, `.fold()`, `.collect()` e `.sum()`) só são executadas quando consumidas, processando os elementos em uma única passagem e evitando cálculos intermediários desnecessários.
* **Iteradores Customizados:** Estruturas próprias (como um `Counter`) podem implementar `Iterator` para aproveitar nativamente todo o ecossistema funcional da biblioteca padrão.
* **Imutabilidade e Funções de Ordem Superior:** Variáveis imutáveis por padrão e funções que recebem *closures* (como `filter` e `map`) reduzem efeitos colaterais e tornam os algoritmos mais declarativos, previsíveis e fáceis de depurar.

### Concorrência em Rust para Algoritmos Paralelos

* ***Threads* (`std::thread`):** Permitem dividir dados em blocos e processar partes de um algoritmo simultaneamente em múltiplos núcleos de CPU (paralelismo de dados, como no *Merge Sort* paralelo usando `split_at_mut` e `join`).
* **Canais (*Channels*):** Comunicação unidirecional entre *threads* por troca de mensagens (`Sender` e `Receiver`), desacoplando o compartilhamento de dados e evitando condições de corrida.
* ***Mutex* e Operações Atômicas:** `std::sync::Mutex` garante acesso exclusivo a estados mutáveis compartilhados (com risco de *deadlock* se mal sincronizado), enquanto tipos atômicos (`std::sync::atomic::AtomicUsize`) oferecem sincronização *lock-free* de baixa latência para contadores e *flags*.
* **Paralelismo Baseado em Tarefas (`async`/`await`):** Junto a *runtimes* como `tokio` ou `async-std`, permite concorrência não-bloqueante altamente eficiente para operações intensivas de I/O (como requisições de rede simultâneas).

### Conclusão e Prática

### Conclusão e Prática

* O capítulo encerra incentivando a fixação por meio de exercícios práticos em Rust focados em percurso recursivo de árvores com *move semantics*, ordenação genérica com *traits* customizadas, *pipelines* de dados com iteradores preguiçosos, multiplicação paralela de matrizes com *threads* e sincronização, e gerenciamento de múltiplas referências com *lifetimes* explícitos.

---

## Capítulo 4 — Design de Algoritmos e Tempos de Execução

Este capítulo explora a relação entre o design de algoritmos e seu desempenho, conectando análise assintótica, paradigmas clássicos, otimização prática e a escolha estratégica de estruturas de dados em **Rust**.

### Compreendendo a Complexidade Algorítmica
* **Notações Assintóticas:** Avaliam o comportamento do algoritmo conforme a entrada ($n$) cresce, descartando constantes e termos de menor ordem:
  * **Big-O ($O$):** Limite superior (pior caso ou teto de crescimento).
  * **Big-$\Omega$ ($\Omega$):** Limite inferior (melhor caso ou piso mínimo de operações).
  * **Big-$\Theta$ ($\Theta$):** Limite firme/justo (*tight bound*), quando o crescimento superior e inferior coincidem.
* **Cenários de Análise:** Diferenciação entre pior caso (garantia crítica de desempenho), melhor caso (otimista) e caso médio (comportamento esperado na prática).
* **Complexidades de Tempo Comuns:**
  * **$O(1)$ (Constante):** Acesso direto por índice em *array*.
  * **$O(\log n)$ (Logarítmica):** Busca binária (reduz o espaço de busca pela metade a cada passo).
  * **$O(n)$ (Linear):** Busca linear inspecionando elemento por elemento.
  * **$O(n \log n)$ (Linearítmica):** Ordenações eficientes como *Merge Sort* e *Heapsort*.
  * **$O(n^2)$ e $O(n^3)$ (Quadrática e Cúbica):** Laços aninhados (*Bubble Sort*, *Insertion Sort*, multiplicação ingênua de matrizes).
  * **$O(2^n)$ e $O(n!)$ (Exponencial e Fatorial):** Força bruta combinatória e recursões sem otimização (ex.: Caixeiro Viajante ingênuo e permutações).
* **Complexidade de Espaço e Fatores Práticos:** Mede a memória total usada (entrada, estruturas auxiliares e pilha de recursão). Na prática, localidade de *cache*, arquitetura de *hardware* e otimizações do compilador exigem complementar a teoria com *benchmarks* reais.

### Técnicas de Design de Algoritmos
* **Divisão e Conquista:** Divide o problema em subproblemas independentes, resolve-os recursivamente e combina as respostas (ex.: *Merge Sort*, *Quicksort* e Busca Binária).
* **Programação Dinâmica (DP):** Resolve subproblemas sobrepostos armazenando resultados intermediários (*memoization* ou tabelas) para evitar recálculos (ex.: Fibonacci em $O(n)$, Problema da Mochila em $O(nW)$ e Multiplicação de Cadeia de Matrizes).
* **Algoritmos Gulosos (*Greedy*):** Escolhem a opção localmente ótima a cada etapa buscando o ótimo global em problemas com subestrutura ótima (ex.: Prim e Kruskal para Árvore Geradora Mínima, e Dijkstra para caminhos mínimos sem pesos negativos).
* **Backtracking:** Constrói soluções incrementalmente e abandona (*backtracks*) caminhos inválidos assim que violam restrições (ex.: *N-Queens* e *Subset Sum*).
* **Branch and Bound:** Estende o *backtracking* para problemas de otimização, podando ramos cujo limite calculado não supera a melhor solução já encontrada (ex.: Problema do Caixeiro Viajante e Programação Linear Inteira).
* **Algoritmos Randomizados:** Usam aleatoriedade para simplificar a lógica e evitar piores casos determinísticos (ex.: *Quicksort* com pivô aleatório e métodos de Monte Carlo).

### Medição e Otimização de Desempenho
* **Análise Empírica e *Profiling*:** Uso de *benchmarks* (`cargo bench`, `std::time`) e *profilers* (`perf`, `cargo-flamegraph`) para medir tempo real e localizar gargalos (*hot spots*).
* **Micro-otimizações vs. Macro-otimizações:** Técnicas como *loop unrolling*, `#[inline]` e redução de *cache misses* ajudam, mas melhorar a complexidade algorítmica traz ganhos muito superiores.
* **Paralelização e Memória:** Distribuição de tarefas em múltiplos núcleos usando *threads* e canais (com segurança garantida pelo *ownership*), além de compactação de dados (manipulação de bits e layout eficiente de memória).

### O Papel das Estruturas de Dados na Eficiência
* **Escolha Guiada pela Operação:**
  * `HashMap`: Busca, inserção e remoção em $O(1)$ médio (pode degradar para $O(n)$ em colisões extremas).
  * Árvores Balanceadas (`BTreeMap`, AVL, Rubro-Negra): Mantêm dados ordenados com operações previsíveis em $O(\log n)$.
  * *Heaps* (`BinaryHeap`): Ideais para filas de prioridade com acesso rápido ao maior/menor elemento e atualização em $O(\log n)$.
  * `VecDeque`: Operações eficientes nas duas extremidades para filas.
* **Estáticas vs. Dinâmicas:** *Arrays* fixos oferecem previsibilidade e excelente localidade de *cache*, enquanto estruturas dinâmicas (`Vec`, listas encadeadas) priorizam flexibilidade de tamanho ao custo de alocações.
* **Estruturas Avançadas e Casos Reais:** *Tries* (buscas por prefixo/autocompletar), *Segment Trees* (consultas de intervalo em $O(\log n)$), *Suffix Trees* (processamento de strings), *B-Trees* em bancos de dados e representações de grafos em roteamento de rede.

### Conclusão e Prática
* O capítulo encerra propondo exercícios práticos em Rust focados em comparar complexidades com *benchmarks* (busca linear, binária e *bubble sort*), visualizar a recursão do *Merge Sort*, otimizar memória na Programação Dinâmica (Mochila 1D vs. 2D), identificar gargalos com *profiling* e comparar *Tries* contra tabelas hash.


--- 

## Referências

Evan Pradipta Hardinatha et al. *Modern Data Structures and Algorithms in Rust*.