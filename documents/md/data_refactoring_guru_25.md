# Iterator

Também conhecido como: Iterador

## Propósito

O **Iterator** é um padrão de projeto comportamental que permite a você percorrer elementos de uma coleção sem expor as representações dele (lista, pilha, árvore, etc.)

Padrão de projeto Iterator

<!-- image -->

## Problema

Coleções são um dos tipos de dados mais usados em programação. Não obstante, uma coleção é apenas um contêiner para um grupo de objetos.

Vários tipos de coleções

<!-- image -->

A maioria das coleções armazena seus elementos em listas simples. Contudo, alguns deles são baseados em pilhas, árvores, grafos, e outras estruturas complexas de dados.

Mas independente de quão complexa uma coleção é estruturada, ela deve fornecer uma maneira de acessar seus elementos para que outro código possa usá-los. Deve haver uma maneira de ir de elemento em elemento na coleção sem ter que acessar os mesmos elementos repetidamente.

Isso parece uma tarefa fácil se você tem uma coleção baseada numa lista. Você faz um loop em todos os elementos. Mas como você faz a travessia dos elementos de uma estrutura de dados complexas sequencialmente, tais como uma árvore. Por exemplo, um dia você pode apenas precisar percorrer em profundidade em uma árvore. No dia seguinte você pode precisar percorrer na amplitude. E na semana seguinte, você pode precisar algo diferente, como um acesso aleatório aos elementos da árvore.

Vários algoritmos de travessia

<!-- image -->

Adicionando mais e mais algoritmos de travessia para uma coleção gradualmente desfoca sua responsabilidade primária, que é um armazenamento de dados eficiente. Além disso, alguns algoritmos podem ser feitos para aplicações específicas, então incluí-los em uma coleção genérica pode ser estranho.

Por outro lado, o código cliente que deveria trabalhar com várias coleções pode não se importar com a maneira que elas armazenam seus elementos. Contudo, uma vez que todas as coleções fornecem diferentes maneiras de acessar seus elementos, você não tem outra opção além de acoplar seu código com as classes de coleções específicas.

## Solução

A ideia principal do padrão Iterator é extrair o comportamento de travessia de uma coleção para um objeto separado chamado um *iterador* .

Iterators implementam vários algoritmos de travessia

<!-- image -->

Além de implementar o algoritmo em si, um objeto iterador encapsula todos os detalhes da travessia, tais como a posição atual e quantos elementos faltam para chegar ao fim. Por causa disso, alguns iteradores podem averiguar a mesma coleção ao mesmo tempo, independentemente um do outro.

Geralmente, os iteradores fornecem um método primário para pegar elementos de uma coleção. O cliente pode manter esse método funcionando até que ele não retorne mais nada, o que significa que o iterador atravessou todos os elementos.

Todos os iteradores devem implementar a mesma interface. Isso faz que o código cliente seja compatível com qualquer tipo de coleção ou qualquer algoritmo de travessia desde que haja um iterador apropriado. Se você precisar de uma maneira especial para a travessia de uma coleção, você só precisa criar uma nova classe iterador, sem ter que mudar a coleção ou o cliente.

## Analogia com o mundo real

Várias maneiras de se caminhar por Roma.

<!-- image -->

Você planeja visitar Roma por alguns dias e visitar todas suas principais atrações e pontos de interesse. Mas uma vez lá, você poderia gastar muito tempo andando em círculos, incapaz de achar até mesmo o Coliseu.

Por outro lado, você pode comprar um guia virtual na forma de app para seu smartphone e usá-lo como navegação. É inteligente e barato, e você pode ficar em lugares interessantes por quanto tempo quiser.

Uma terceira alternativa é gastar um pouco da verba da viagem e contratar um guia local que conhece a cidade como a palma de sua mão. O guia poderia ser capaz de criar um passeio que se adeque a seus gostos, mostrar todas as atrações, e contar um monte de histórias interessantes. Isso seria mais divertido, mas, infelizmente, mais caro também.

Todas essas opções-direções aleatórias criadas em sua cabeça, o navegador do smartphone, ou o guia humano-agem como iteradores sobre a vasta coleção de locais e atrações de Roma.

## Estrutura

Estrutura do padrão de projeto Iterator

<!-- image -->

1. A interface **Iterador** declara as operações necessárias para percorrer uma coleção: buscar o próximo elemento, pegar a posição atual, recomeçar a iteração, etc.
2. **Iteradores Concretos** implementam algoritmos específicos para percorrer uma coleção. O objeto iterador deve monitorar o progresso da travessia por conta própria. Isso permite que diversos iteradores percorram a mesma coleção independentemente de cada um.
3. A interface **Coleção** declara um ou mais métodos para obter os iteradores compatíveis com a coleção. Observe que o tipo do retorno dos métodos deve ser declarado como a interface do iterador para que as coleções concretas possam retornar vários tipos de iteradores.
4. **Coleções Concretas** retornam novas instâncias de uma classe iterador concreta em particular cada vez que o cliente pede por uma. Você pode estar se perguntando, onde está o resto do código da coleção? Não se preocupe, ele deve ficar na mesma classe. É que esses detalhes não são cruciais para o padrão atual, então optamos por omiti-los.
5. O **Cliente** trabalha tanto com as coleções como os iteradores através de suas interfaces. Dessa forma o cliente não fica acoplado a suas classes concretas, permitindo que você use várias coleções e iteradores com o mesmo código cliente. Tipicamente, os clientes não criam iteradores por conta própria, mas ao invés disso os obtêm das coleções. Ainda assim, em certos casos, o cliente pode criar um diretamente; por exemplo, quando o cliente define seu próprio iterador especial.

## Pseudocódigo

Neste exemplo, o padrão **Iterator** é usado para percorrer uma coleção especial que encapsula acesso ao grafo social do Facebook. A coleção fornece vários iteradores que podem percorrer perfis de várias maneiras.

Exemplo de uma iteração sobre perfis sociais.

<!-- image -->

O iterador 'amigos' pode ser usado para verificar os amigos de um dado perfil. O iterador 'colegas' faz a mesma coisa, exceto por omitir amigos que não trabalham na mesma companhia como uma pessoa alvo. Ambos iteradores implementam uma interface comum que permite os clientes recuperar os perfis sem mergulhar nos detalhes de implementação como autenticação e pedidos REST.

O código cliente não está acoplado à classes concretas porque funciona com coleções e iteradores somente através de interfaces. Se você decidir conectar sua aplicação com uma nova rede social, você simplesmente precisa fornecer as novas classes de iteração e coleção sem mudar o código existente.

## Aplicabilidade

Utilize o padrão Iterator quando sua coleção tiver uma estrutura de dados complexa por debaixo dos panos, mas você quer esconder a complexidade dela de seus clientes (seja por motivos de conveniência ou segurança).

O iterador encapsula os detalhes de se trabalhar com uma estrutura de dados complexa, fornecendo ao cliente vários métodos simples para acessar os elementos da coleção. Embora essa abordagem seja muito conveniente para o cliente, ela também protege a coleção de ações descuidadas ou maliciosas que o cliente poderia fazer se estivesse trabalhando com as coleções diretamente.

Utilize o padrão para reduzir a duplicação de código de travessia em sua aplicação.

O código de algoritmos de iteração não triviais tendem a ser muito pesados. Quando colocados dentro da lógica de negócio da aplicação, ele pode desfocar a responsabilidade do codigo original e torná-lo um código de difícil manutenção. Mover o código de travessia para os iteradores designados pode ajudar você a tornar o código da aplicação mais enxuto e limpo.

Utilize o Iterator quando você quer que seu código seja capaz de percorrer diferentes estruturas de dados ou quando os tipos dessas estruturas são desconhecidos de antemão.

O padrão fornece um par de interfaces genérica tanto para coleções como para iteradores. Já que seu código agora usa essas interfaces, ele ainda vai funcionar se você passar diversos tipos de coleções e iteradores que implementam essas interfaces.

## Como implementar

1. Declare a interface do iterador. Ao mínimo, ela deve ter um método para buscar o próximo elemento de uma coleção. Mas por motivos de conveniência você pode adicionar alguns outros métodos, tais como recuperar o elemento anterior, saber a posição atual, e checar o fim da iteração.
2. Declare a interface da coleção e descreva um método para buscar iteradores. O tipo de retorno deve ser igual à interface do iterador. Você pode declarar métodos parecidos se você planeja ter grupos distintos de iteradores.
3. Implemente classes iterador concretas para as coleções que você quer percorrer com iteradores. Um objeto iterador deve ser ligado com uma única instância de coleção. Geralmente esse link é estabelecido através do construtor do iterador.
4. Implemente a interface da coleção na suas classes de coleção. A ideia principal é fornecer ao cliente com um atalho para criar iteradores, customizados para uma classe coleção em particular. O objeto da coleção deve passar a si mesmo para o construtor do iterador para estabelecer um link entre eles.
5. Vá até o código cliente e substitua todo o código de travessia de coleção com pelo uso de iteradores. O cliente busca um novo objeto iterador a cada vez que precisa iterar sobre os elementos de uma coleção.

## Prós e contras

- *Princípio de responsabilidade única* . Você pode limpar o código cliente e as coleções ao extrair os pesados algoritmos de travessia para classes separadas.
- *Princípio aberto/fechado* . Você pode implementar novos tipos de coleções e iteradores e passá-los para o código existente sem quebrar coisa alguma.
- Você pode iterar sobre a mesma coleção em paralelo porque cada objeto iterador contém seu próprio estado de iteração.
- Pelas mesmas razões, você pode atrasar uma iteração e continuá-la quando necessário.

- Aplicar o padrão pode ser um preciosismo se sua aplicação só trabalha com coleções simples.
- Usar um iterador pode ser menos eficiente que percorrer elementos de algumas coleções especializadas diretamente.

## Relações com outros padrões

- Você pode usar [Iteradores](/pt-br/design-patterns/iterator) para percorrer árvores [Composite](/pt-br/design-patterns/composite) .
- Você pode usar o [Factory Method](/pt-br/design-patterns/factory-method) junto com o [Iterator](/pt-br/design-patterns/iterator) para permitir que uma coleção de subclasses retornem diferentes tipos de iteradores que são compatíveis com as coleções.
- Você pode usar o [Memento](/pt-br/design-patterns/memento) junto com o [Iterator](/pt-br/design-patterns/iterator) para capturar o estado de iteração atual e revertê-lo se necessário.
- Você pode usar o [Visitor](/pt-br/design-patterns/visitor) junto com o [Iterator](/pt-br/design-patterns/iterator) para percorrer uma estrutura de dados complexas e executar alguma operação sobre seus elementos, mesmo se eles todos tenham classes diferentes.

## Exemplos de código

Iterator em C#

<!-- image -->

Iterator em C++

<!-- image -->

Iterator em Go

<!-- image -->

Iterator em Java

<!-- image -->

Iterator em PHP

<!-- image -->

Iterator em Python

<!-- image -->

Iterator em Ruby

<!-- image -->

Iterator em Rust

<!-- image -->

Iterator em Swift

<!-- image -->

Iterator em TypeScript

<!-- image -->

<!-- image -->

### Apoie nosso website gratuito e ganhe o eBook!

- 22 padrões de projeto e 8 princípios explicados a fundo.
- 439 páginas bem estruturadas, fáceis de se ler e livres de jargões.
- 225 diagramas e ilustrações claras e úteis.
- Um arquivo com exemplos de código em 11 línguas.
- Suportado por todos os dispositivos: formatos PDF/EPUB/MOBI/KFX.

[Saiba mais...](/pt-br/design-patterns/book)

#### Leia a seguir

[Mediator](/pt-br/design-patterns/mediator)

#### Voltar

[Command](/pt-br/design-patterns/command)

<!-- image -->

Este artigo é parte de nosso eBook **Mergulho nos Padrões de Projeto** .

[Saiba mais...](/pt-br/design-patterns/book)

Refactoring.Guru

<!-- image -->

- [Conteúdo Premium](/pt-br/store)
    - [Mergulho nos Padrões de Projeto](/pt-br/design-patterns/book)
    - [Curso de Refatoração](/pt-br/refactoring/course)
- [Padrões de Projeto](/pt-br/design-patterns)
    - [O que é um padrão](/pt-br/design-patterns/what-is-pattern)
        - [O que é um padrão de projeto?](/pt-br/design-patterns/what-is-pattern)
        - [História dos padrões](/pt-br/design-patterns/history)
        - [Por que devo aprender padrões?](/pt-br/design-patterns/why-learn-patterns)
        - [Crítica dos padrões](/pt-br/design-patterns/criticism)
        - [Classificação dos padrões](/pt-br/design-patterns/classification)
    - [Catálogo](/pt-br/design-patterns/catalog)
    - [Padrões criacionais](/pt-br/design-patterns/creational-patterns)
        - [Factory Method](/pt-br/design-patterns/factory-method)
        - [Abstract Factory](/pt-br/design-patterns/abstract-factory)
        - [Builder](/pt-br/design-patterns/builder)
        - [Prototype](/pt-br/design-patterns/prototype)
        - [Singleton](/pt-br/design-patterns/singleton)
    - [Padrões estruturais](/pt-br/design-patterns/structural-patterns)
        - [Adapter](/pt-br/design-patterns/adapter)
        - [Bridge](/pt-br/design-patterns/bridge)
        - [Composite](/pt-br/design-patterns/composite)
        - [Decorator](/pt-br/design-patterns/decorator)
        - [Facade](/pt-br/design-patterns/facade)
        - [Flyweight](/pt-br/design-patterns/flyweight)
        - [Proxy](/pt-br/design-patterns/proxy)
    - [Padrões comportamentais](/pt-br/design-patterns/behavioral-patterns)
        - [Chain of Responsibility](/pt-br/design-patterns/chain-of-responsibility)
        - [Command](/pt-br/design-patterns/command)
        - [Iterator](/pt-br/design-patterns/iterator)
        - [Mediator](/pt-br/design-patterns/mediator)
        - [Memento](/pt-br/design-patterns/memento)
        - [Observer](/pt-br/design-patterns/observer)
        - [State](/pt-br/design-patterns/state)
        - [Strategy](/pt-br/design-patterns/strategy)
        - [Template Method](/pt-br/design-patterns/template-method)
        - [Visitor](/pt-br/design-patterns/visitor)
    - [Exemplos de código](/pt-br/design-patterns/examples)
        - [C#](/pt-br/design-patterns/csharp)
        - [C++](/pt-br/design-patterns/cpp)
        - [Go](/pt-br/design-patterns/go)
        - [Java](/pt-br/design-patterns/java)
        - [PHP](/pt-br/design-patterns/php)
        - [Python](/pt-br/design-patterns/python)
        - [Ruby](/pt-br/design-patterns/ruby)
        - [Rust](/pt-br/design-patterns/rust)
        - [Swift](/pt-br/design-patterns/swift)
        - [TypeScript](/pt-br/design-patterns/typescript)
- [Refatoração em breve](/pt-br/refactoring)
    - [What is Refactoring](/pt-br/refactoring/what-is-refactoring)
        - [Clean code](/pt-br/refactoring/what-is-refactoring)
        - [Technical debt](/pt-br/refactoring/technical-debt)
        - [When to refactor](/pt-br/refactoring/when)
        - [How to refactor](/pt-br/refactoring/how-to)
    - [Catalog](/pt-br/refactoring/catalog)
    - [Code Smells](/pt-br/refactoring/smells)
        - [Bloaters](/pt-br/refactoring/smells/bloaters)
            - [Long Method](/pt-br/smells/long-method)
            - [Large Class](/pt-br/smells/large-class)
            - [Primitive Obsession](/pt-br/smells/primitive-obsession)
            - [Long Parameter List](/pt-br/smells/long-parameter-list)
            - [Data Clumps](/pt-br/smells/data-clumps)
        - [Object-Orientation Abusers](/pt-br/refactoring/smells/oo-abusers)
            - [Switch Statements](/pt-br/smells/switch-statements)
            - [Temporary Field](/pt-br/smells/temporary-field)
            - [Refused Bequest](/pt-br/smells/refused-bequest)
            - [Alternative Classes with Different Interfaces](/pt-br/smells/alternative-classes-with-different-interfaces)
        - [Change Preventers](/pt-br/refactoring/smells/change-preventers)
            - [Divergent Change](/pt-br/smells/divergent-change)
            - [Shotgun Surgery](/pt-br/smells/shotgun-surgery)
            - [Parallel Inheritance Hierarchies](/pt-br/smells/parallel-inheritance-hierarchies)
        - [Dispensables](/pt-br/refactoring/smells/dispensables)
            - [Comments](/pt-br/smells/comments)
            - [Duplicate Code](/pt-br/smells/duplicate-code)
            - [Lazy Class](/pt-br/smells/lazy-class)
            - [Data Class](/pt-br/smells/data-class)
            - [Dead Code](/pt-br/smells/dead-code)
            - [Speculative Generality](/pt-br/smells/speculative-generality)
        - [Couplers](/pt-br/refactoring/smells/couplers)
            - [Feature Envy](/pt-br/smells/feature-envy)
            - [Inappropriate Intimacy](/pt-br/smells/inappropriate-intimacy)
            - [Message Chains](/pt-br/smells/message-chains)
            - [Middle Man](/pt-br/smells/middle-man)
        - [Other Smells](/pt-br/refactoring/smells/other)
            - [Incomplete Library Class](/pt-br/smells/incomplete-library-class)
    - [Refactorings](/pt-br/refactoring/techniques)
        - [Composing Methods](/pt-br/refactoring/techniques/composing-methods)
            - [Extract Method](/pt-br/extract-method)
            - [Inline Method](/pt-br/inline-method)
            - [Extract Variable](/pt-br/extract-variable)
            - [Inline Temp](/pt-br/inline-temp)
            - [Replace Temp with Query](/pt-br/replace-temp-with-query)
            - [Split Temporary Variable](/pt-br/split-temporary-variable)
            - [Remove Assignments to Parameters](/pt-br/remove-assignments-to-parameters)
            - [Replace Method with Method Object](/pt-br/replace-method-with-method-object)
            - [Substitute Algorithm](/pt-br/substitute-algorithm)
        - [Moving Features between Objects](/pt-br/refactoring/techniques/moving-features-between-objects)
            - [Move Method](/pt-br/move-method)
            - [Move Field](/pt-br/move-field)
            - [Extract Class](/pt-br/extract-class)
            - [Inline Class](/pt-br/inline-class)
            - [Hide Delegate](/pt-br/hide-delegate)
            - [Remove Middle Man](/pt-br/remove-middle-man)
            - [Introduce Foreign Method](/pt-br/introduce-foreign-method)
            - [Introduce Local Extension](/pt-br/introduce-local-extension)
        - [Organizing Data](/pt-br/refactoring/techniques/organizing-data)
            - [Self Encapsulate Field](/pt-br/self-encapsulate-field)
            - [Replace Data Value with Object](/pt-br/replace-data-value-with-object)
            - [Change Value to Reference](/pt-br/change-value-to-reference)
            - [Change Reference to Value](/pt-br/change-reference-to-value)
            - [Replace Array with Object](/pt-br/replace-array-with-object)
            - [Duplicate Observed Data](/pt-br/duplicate-observed-data)
            - [Change Unidirectional Association to Bidirectional](/pt-br/change-unidirectional-association-to-bidirectional)
            - [Change Bidirectional Association to Unidirectional](/pt-br/change-bidirectional-association-to-unidirectional)
            - [Replace Magic Number with Symbolic Constant](/pt-br/replace-magic-number-with-symbolic-constant)
            - [Encapsulate Field](/pt-br/encapsulate-field)
            - [Encapsulate Collection](/pt-br/encapsulate-collection)
            - [Replace Type Code with Class](/pt-br/replace-type-code-with-class)
            - [Replace Type Code with Subclasses](/pt-br/replace-type-code-with-subclasses)
            - [Replace Type Code with State/Strategy](/pt-br/replace-type-code-with-state-strategy)
            - [Replace Subclass with Fields](/pt-br/replace-subclass-with-fields)
        - [Simplifying Conditional Expressions](/pt-br/refactoring/techniques/simplifying-conditional-expressions)
            - [Decompose Conditional](/pt-br/decompose-conditional)
            - [Consolidate Conditional Expression](/pt-br/consolidate-conditional-expression)
            - [Consolidate Duplicate Conditional Fragments](/pt-br/consolidate-duplicate-conditional-fragments)
            - [Remove Control Flag](/pt-br/remove-control-flag)
            - [Replace Nested Conditional with Guard Clauses](/pt-br/replace-nested-conditional-with-guard-clauses)
            - [Replace Conditional with Polymorphism](/pt-br/replace-conditional-with-polymorphism)
            - [Introduce Null Object](/pt-br/introduce-null-object)
            - [Introduce Assertion](/pt-br/introduce-assertion)
        - [Simplifying Method Calls](/pt-br/refactoring/techniques/simplifying-method-calls)
            - [Rename Method](/pt-br/rename-method)
            - [Add Parameter](/pt-br/add-parameter)
            - [Remove Parameter](/pt-br/remove-parameter)
            - [Separate Query from Modifier](/pt-br/separate-query-from-modifier)
            - [Parameterize Method](/pt-br/parameterize-method)
            - [Replace Parameter with Explicit Methods](/pt-br/replace-parameter-with-explicit-methods)
            - [Preserve Whole Object](/pt-br/preserve-whole-object)
            - [Replace Parameter with Method Call](/pt-br/replace-parameter-with-method-call)
            - [Introduce Parameter Object](/pt-br/introduce-parameter-object)
            - [Remove Setting Method](/pt-br/remove-setting-method)
            - [Hide Method](/pt-br/hide-method)
            - [Replace Constructor with Factory Method](/pt-br/replace-constructor-with-factory-method)
            - [Replace Error Code with Exception](/pt-br/replace-error-code-with-exception)
            - [Replace Exception with Test](/pt-br/replace-exception-with-test)
        - [Dealing with Generalization](/pt-br/refactoring/techniques/dealing-with-generalization)
            - [Pull Up Field](/pt-br/pull-up-field)
            - [Pull Up Method](/pt-br/pull-up-method)
            - [Pull Up Constructor Body](/pt-br/pull-up-constructor-body)
            - [Push Down Method](/pt-br/push-down-method)
            - [Push Down Field](/pt-br/push-down-field)
            - [Extract Subclass](/pt-br/extract-subclass)
            - [Extract Superclass](/pt-br/extract-superclass)
            - [Extract Interface](/pt-br/extract-interface)
            - [Collapse Hierarchy](/pt-br/collapse-hierarchy)
            - [Form Template Method](/pt-br/form-template-method)
            - [Replace Inheritance with Delegation](/pt-br/replace-inheritance-with-delegation)
            - [Replace Delegation with Inheritance](/pt-br/replace-delegation-with-inheritance)

[Conectar](https://refactoring.guru/pt-br/login)

[Contate-nos](https://feedback.refactoring.guru/)

Refactoring.Guru

<!-- image -->

[Minha loja](/pt-br/store)

- Português Brasileiro [English](https://refactoring.guru/design-patterns/iterator) [Español](https://refactoring.guru/es/design-patterns/iterator) [Français](https://refactoring.guru/fr/design-patterns/iterator) [日本語](https://refactoring.guru/ja/design-patterns/iterator) [한국어](https://refactoring.guru/ko/design-patterns/iterator) [Polski](https://refactoring.guru/pl/design-patterns/iterator) [Português Brasileiro](https://refactoring.guru/pt-br/design-patterns/iterator) [Русский](https://refactoring.guru/ru/design-patterns/iterator) [Українська](https://refactoring.guru/uk/design-patterns/iterator) [中文](https://refactoringguru.cn/design-patterns/iterator)
- [Contate-nos](https://feedback.refactoring.guru/?show_feedback_form_private=true)
- [Conectar](https://refactoring.guru/pt-br/login)