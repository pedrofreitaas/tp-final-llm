# Bridge

Também conhecido como: Ponte

## Propósito

O **Bridge** é um padrão de projeto estrutural que permite que você divida uma classe grande ou um conjunto de classes intimamente ligadas em duas hierarquias separadas-abstração e implementação-que podem ser desenvolvidas independentemente umas das outras.

Padrão de projeto Bridge

<!-- image -->

## Problema

*Abstração? Implementação?* Soam um pouco assustadoras? Fique calmo que vamos considerar um exemplo simples.

Digamos que você tem uma classe `Forma` geométrica com um par de subclasses: `Círculo` e `Quadrado` . Você quer estender essa hierarquia de classe para incorporar cores, então você planeja criar as subclasses de forma `Vermelho` e `Azul` . Contudo, já que você já tem duas subclasses, você precisa criar quatro combinações de classe tais como `CírculoAzul` e `QuadradoVermelho` .

Problema padrão Bridge

<!-- image -->

Adicionar novos tipos de forma e cores à hierarquia irá fazê-la crescer exponencialmente. Por exemplo, para adicionar uma forma de triângulo você vai precisar introduzir duas subclasses, uma para cada cor. E depois disso, adicionando uma nova cor será necessário três subclasses, uma para cada tipo de forma. Quanto mais longe vamos, pior isso fica.

## Solução

Esse problema ocorre porque estamos tentando estender as classes de forma em duas dimensões diferentes: por forma e por cor. Isso é um problema muito comum com herança de classe.

O padrão Bridge tenta resolver esse problema ao trocar de herança para composição do objeto. Isso significa que você extrai uma das dimensões em uma hierarquia de classe separada, para que as classes originais referenciem um objeto da nova hierarquia, ao invés de ter todos os seus estados e comportamentos dentro de uma classe.

Solução sugerida pelo padrão Bridge

<!-- image -->

Seguindo essa abordagem nós podemos extrair o código relacionado à cor em sua própria classe com duas subclasses: `Vermelho` e `Azul` . A classe `Forma` então ganha um campo de referência apontando para um dos objetos de cor. Agora a forma pode delegar qualquer trabalho referente a cor para o objeto ligado a cor. Aquela referência vai agir como uma ponte entre as classes `Forma` e `Cor` . De agora em diante, para adicionar novas cores não será necessário mudar a hierarquia da forma e vice versa.

#### Abstração e implementação

O livro GoF "Gang of Four" (Gangue dos Quatro) é um apelido dado aos quatro autores do livro original sobre padrões de projeto: *Padrões de Projeto: Elementos de Software Reutilizáveis Orientados a Objetos* [https://refactoring.guru/pt-br/gof-book](https://refactoring.guru/pt-br/gof-book) . introduz os termos *Abstração* e *Implementação* como parte da definição do Bridge. Na minha opinião, os termos soam muito acadêmicos e fazem o padrão parecer algo mais complicado do que realmente é. Tendo lido o exemplo simples com formas e cores, vamos decifrar o significado por trás das palavras assustadoras do livro GoF.

*Abstração* (também chamado de *interface* ) é uma camada de controle de alto nível para alguma entidade. Essa camada não deve fazer nenhum tipo de trabalho por conta própria. Ela deve delegar o trabalho para a camada de *implementação* (também chamada de *plataforma* ).

Observe que não estamos falando sobre *interfaces* ou *classes abstratas* da sua linguagem de programação. São coisas diferentes.

Quando falamos sobre aplicações reais, a abstração pode ser representada por uma interface gráfica de usuário (GUI), e a implementação pode ser o código subjacente do sistema operacional (API) a qual a camada GUI chama em resposta às interações do usuário.

Geralmente falando, você pode estender tal aplicação em duas direções independentes:

- Ter diversas GUIs diferentes (por exemplo, feitas para clientes regulares ou administradores).
- Suportar diversas APIs diferente (por exemplo, para ser capaz de lançar a aplicação no Windows, Linux e macOS).

No pior dos cenários, essa aplicação pode se parecer como uma enorme tigela de espaguete onde centenas de condicionais conectam diferentes tipos de GUI com vários APIs por todo o código.

Lidar com modificações é muito mais fácil em um código modular

<!-- image -->

Você pode trazer ordem para esse caos extraindo o código relacionado a específicas combinações interface-plataforma para classes separadas. Contudo, logo você vai descobrir que existirão *muitas* dessas classes. A hierarquia de classes irá crescer exponencialmente porque adicionando um novo GUI ou suportando um API diferente irá ser necessário criar mais e mais classes.

Vamos tentar resolver esse problema com o padrão Bridge. Ele sugere que as classes sejam divididas em duas hierarquias:

- Abstração: a camada GUI da aplicação.
- Implementação: As APIs do sistema operacional.

Uma das maneiras de se estruturar uma aplicação multiplataforma.

<!-- image -->

O objeto da abstração controla a aparência da aplicação, delegando o verdadeiro trabalho para o objeto de implementação ligado. Implementações diferentes são intercambiáveis desde que sigam uma interface comum, permitindo que a mesma GUI trabalhe no Windows e Linux.

Como resultado você pode mudar as classes GUI sem tocar nas classes ligadas a API. Além disso, adicionar suporte para outro sistema operacional só requer a criação de uma subclasse na hierarquia de implementação.

## Estrutura

Padrão de projeto Bridge

<!-- image -->

1. A **Abstração** fornece a lógica de controle de alto nível. Ela depende do objeto de implementação para fazer o verdadeiro trabalho de baixo nível.
2. A **Implementação** declara a interface que é comum para todas as implementações concretas. Um abstração só pode se comunicar com um objeto de implementação através de métodos que são declarados aqui. A abstração pode listar os mesmos métodos que a implementação, mas geralmente a abstração declara alguns comportamentos complexos que dependem de uma ampla variedade de operações primitivas declaradas pela implementação.
3. **Implementações Concretas** contém código plataforma-específicos.
4. **Abstrações Refinadas** fornecem variantes para controle da lógica. Como seu superior, trabalham com diferentes implementações através da interface geral de implementação.
5. Geralmente o **Cliente** está apenas interessado em trabalhar com a abstração. Contudo, é trabalho do cliente ligar o objeto de abstração com um dos objetos de implementação.

## Pseudocódigo

Este exemplo ilustra como o padrão **Bridge** pode ajudar a dividir o código monolítico de uma aplicação que gerencia dispositivos e seus controles remotos. As classes `Dispositivo` agem como a implementação, enquanto que as classes `Controle` agem como abstração.

A hierarquia de classe original é dividida em duas partes: dispositivos e controles remotos.

<!-- image -->

A classe de controle remoto base declara um campo de referência que liga ela com um objeto de dispositivo. Todos os controles trabalham com dispositivos através da interface geral de dispositivo, que permite que o mesmo controle suporte múltiplos tipos de dispositivo.

Você pode desenvolver as classes de controle remoto independentemente das classes de dispositivo. Tudo que é necessário é criar uma nova subclasse de controle. Por exemplo, um controle remoto básico pode ter apenas dois botões, mas você pode estendê-lo com funcionalidades adicionais, tais como uma bateria adicional ou touchscreen.

O código cliente liga o tipo de controle remoto desejado com um objeto dispositivo específico através do construtor do controle.

## Aplicabilidade

Utilize o padrão Bridge quando você quer dividir e organizar uma classe monolítica que tem diversas variantes da mesma funcionalidade (por exemplo, se a classe pode trabalhar com diversos servidores de base de dados).

Quanto maior a classe se torna, mais difícil é de entender como ela funciona, e mais tempo se leva para fazer mudanças. As mudanças feitas para uma das variações de funcionalidade podem precisar de mudanças feitas em toda a classe, o que quase sempre resulta em erros ou falha em lidar com efeitos colaterais.

O padrão Bridge permite que você divida uma classe monolítica em diversas hierarquias de classe. Após isso, você pode modificar as classes em cada hierarquia independentemente das classes nas outras. Essa abordagem simplifica a manutenção do código e minimiza o risco de quebrar o código existente.

Utilize o padrão quando você precisa estender uma classe em diversas dimensões ortogonais (independentes).

O Bridge sugere que você extraia uma hierarquia de classe separada para cada uma das dimensões. A classe original delega o trabalho relacionado para os objetos pertencentes àquelas hierarquias ao invés de fazer tudo por conta própria.

Utilize o Bridge se você precisar ser capaz de trocar implementações durante o momento de execução.

Embora seja opcional, o padrão Bridge permite que você substitua o objeto de implementação dentro da abstração. É tão fácil quanto designar um novo valor para um campo.

*A propósito, este último item é o maior motivo pelo qual muitas pessoas confundem o Bridge com o padrão* [*Strategy*](/pt-br/design-patterns/strategy) *. Lembre-se que um padrão é mais que apenas uma maneira de estruturar suas classes. Ele também pode comunicar intenções e resolver um problema.*

## Como implementar

1. Identifique as dimensões ortogonais em suas classes. Esses conceitos independentes podem ser: abstração/plataforma, domínio/infraestrutura, front-end/back-end, ou interface/implementação.
2. Veja quais operações o cliente precisa e defina-as na classe abstração base.
3. Determine as operações disponíveis em todas as plataformas. Declare aquelas que a abstração precisa na interface geral de implementação.
4. Crie classes concretas de implementação para todas as plataformas de seu domínio, mas certifique-se que todas elas sigam a interface de implementação.
5. Dentro da classe de abstração, adicione um campo de referência para o tipo de implementação. A abstração delega a maior parte do trabalho para o objeto de implementação que foi referenciado neste campo.
6. Se você tem diversas variantes de lógica de alto nível, crie abstrações refinadas para cada variante estendendo a classe de abstração básica.
7. O código cliente deve passar um objeto de implementação para o construtor da abstração para associar um com o outro. Após isso, o cliente pode esquecer sobre a implementação e trabalhar apenas com o objeto de abstração.

## Prós e contras

- Você pode criar classes e aplicações independentes de plataforma.
- O código cliente trabalha com abstrações em alto nível. Ele não fica exposto a detalhes de plataforma.
- *Princípio aberto/fechado* . Você pode introduzir novas abstrações e implementações independentemente uma das outras.
- *Princípio de responsabilidade única* . Você pode focar na lógica de alto nível na abstração e em detalhes de plataforma na implementação.

- Você pode tornar o código mais complicado ao aplicar o padrão em uma classe altamente coesa.

## Relações com outros padrões

- O [Bridge](/pt-br/design-patterns/bridge) é geralmente definido com antecedência, permitindo que você desenvolva partes de uma aplicação independentemente umas das outras. Por outro lado, o [Adapter](/pt-br/design-patterns/adapter) é comumente usado em aplicações existentes para fazer com que classes incompatíveis trabalhem bem juntas.
- O [Bridge](/pt-br/design-patterns/bridge) , [State](/pt-br/design-patterns/state) , [Strategy](/pt-br/design-patterns/strategy) (e de certa forma o [Adapter](/pt-br/design-patterns/adapter) ) têm estruturas muito parecidas. De fato, todos esses padrões estão baseados em composição, o que é delegar o trabalho para outros objetos. Contudo, eles todos resolvem problemas diferentes. Um padrão não é apenas uma receita para estruturar seu código de uma maneira específica. Ele também pode comunicar a outros desenvolvedores o problema que o padrão resolve.
- Você pode usar o [Abstract Factory](/pt-br/design-patterns/abstract-factory) junto com o [Bridge](/pt-br/design-patterns/bridge) . Esse pareamento é útil quando algumas abstrações definidas pelo *Bridge* só podem trabalhar com implementações específicas. Neste caso, o *Abstract Factory* pode encapsular essas relações e esconder a complexidade do código cliente.
- Você pode combinar o [Builder](/pt-br/design-patterns/builder) com o [Bridge](/pt-br/design-patterns/bridge) : a classe *diretor* tem um papel de abstração, enquanto que diferentes *construtores* agem como *implementações* .

## Exemplos de código

Bridge em C#

<!-- image -->

Bridge em C++

<!-- image -->

Bridge em Go

<!-- image -->

Bridge em Java

<!-- image -->

Bridge em PHP

<!-- image -->

Bridge em Python

<!-- image -->

Bridge em Ruby

<!-- image -->

Bridge em Rust

<!-- image -->

Bridge em Swift

<!-- image -->

Bridge em TypeScript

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

[Composite](/pt-br/design-patterns/composite)

#### Voltar

[Adapter](/pt-br/design-patterns/adapter)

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

- Português Brasileiro [English](https://refactoring.guru/design-patterns/bridge) [Español](https://refactoring.guru/es/design-patterns/bridge) [Français](https://refactoring.guru/fr/design-patterns/bridge) [日本語](https://refactoring.guru/ja/design-patterns/bridge) [한국어](https://refactoring.guru/ko/design-patterns/bridge) [Polski](https://refactoring.guru/pl/design-patterns/bridge) [Português Brasileiro](https://refactoring.guru/pt-br/design-patterns/bridge) [Русский](https://refactoring.guru/ru/design-patterns/bridge) [Українська](https://refactoring.guru/uk/design-patterns/bridge) [中文](https://refactoringguru.cn/design-patterns/bridge)
- [Contate-nos](https://feedback.refactoring.guru/?show_feedback_form_private=true)
- [Conectar](https://refactoring.guru/pt-br/login)