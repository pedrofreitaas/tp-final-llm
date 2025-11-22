# Decorator

Também conhecido como: Decorador, Envoltório, Wrapper

## Propósito

O **Decorator** é um padrão de projeto estrutural que permite que você acople novos comportamentos para objetos ao colocá-los dentro de invólucros de objetos que contém os comportamentos.

Padrão de projeto Decorator

<!-- image -->

## Problema

Imagine que você está trabalhando em um biblioteca de notificação que permite que outros programas notifiquem seus usuários sobre eventos importantes.

A versão inicial da biblioteca foi baseada na classe `Notificador` que tinha apenas alguns poucos campos, um construtor, e um único método `enviar` . O método podia aceitar um argumento de mensagem de um cliente e enviar a mensagem para uma lista de emails que eram passadas para o notificador através de seu construtor. Uma aplicação de terceiros que agia como cliente deveria criar e configurar o objeto notificador uma vez, e então usá-lo a cada vez que algo importante acontecesse.

Estrutura da biblioteca antes de aplicar o padrão Decorator

<!-- image -->

Em algum momento você se dá conta que os usuários da biblioteca esperam mais que apenas notificações por email. Muitos deles gostariam de receber um SMS acerca de problemas críticos. Outros gostariam de ser notificados no Facebook, e, é claro, os usuários corporativos adorariam receber notificações do Slack.

Estrutura da biblioteca após implementar outros tipos de notificação

<!-- image -->

Quão difícil isso seria? Você estende a classe `Notificador` e coloca os métodos de notificação adicionais nas novas subclasses. Agora o cliente deve ser instanciado à classe de notificação que deseja e usar ela para todas as futura notificações.

Mas então alguém, com razão, pergunta a você, "Por que você não usa diversos tipos de notificação de uma só vez? Se a sua casa pegar fogo, você provavelmente vai querer ser notificado por todos os canais."

Você tenta resolver esse problema criando subclasses especiais que combinam diversos tipos de métodos de notificação dentro de uma classe. Contudo, rapidamente você nota que isso irá inflar o código imensamente, e não só da biblioteca, o código cliente também.

Estrutura da biblioteca após criar combinações de classes

<!-- image -->

Você precisa encontrar outra maneira de estruturar classes de notificação para que o número delas não quebre um recorde do Guinness acidentalmente.

## Solução

Estender uma classe é a primeira coisa que vem à mente quando você precisa alterar o comportamento de um objeto. Contudo, a herança vem com algumas ressalvas sérias que você precisa estar ciente.

- A herança é estática. Você não pode alterar o comportamento de um objeto existente durante o tempo de execução. Você só pode substituir todo o objeto por outro que foi criado de uma subclasse diferente.
- As subclasses só podem ter uma classe pai. Na maioria das linguagens, a herança não permite que uma classe herde comportamentos de múltiplas classes ao mesmo tempo.

Uma das maneiras de superar essas ressalvas é usando *Agregação* ou *Composição Agregação* : objeto A contém objetos B; B pode viver sem A. *Composição* : objeto A consiste de objetos B; A gerencia o ciclo de vida de B; B não pode viver sem A. ao invés de *Herança* . Ambas alternativas funcionam quase da mesma maneira: um objeto *tem uma* referência com outro e delega alguma funcionalidade, enquanto que na herança, o próprio objeto *é* capaz de fazer a função, herdando o comportamento da sua superclasse.

Com essa nova abordagem você pode facilmente substituir o objeto "auxiliador" por outros, mudando o comportamento do contêiner durante o tempo de execução. Um objeto pode usar o comportamento de várias classes, ter referências a múltiplos objetos, e delegar qualquer tipo de trabalho a eles. A agregação/composição é o princípio chave por trás de muitos padrões de projeto, incluindo o Decorator. Falando nisso, vamos voltar à discussão desse padrão.

Herança vs. Agregação

<!-- image -->

"Envoltório" (ing. "wrapper") é o apelido alternativo para o padrão Decorator que expressa claramente a ideia principal dele. Um *envoltório* é um objeto que pode ser ligado com outro objeto *alvo* . O envoltório contém o mesmo conjunto de métodos que o alvo e delega a ele todos os pedidos que recebe. Contudo, o envoltório pode alterar o resultado fazendo alguma coisa ou antes ou depois de passar o pedido para o alvo.

Quando um simples envoltório se torna um verdadeiro decorador? Como mencionei, o envoltório implementa a mesma interface que o objeto envolvido. É por isso que da perspectiva do cliente esses objetos são idênticos. Faça o campo de referência do envoltório aceitar qualquer objeto que segue aquela interface. Isso lhe permitirá cobrir um objeto em múltiplos envoltórios, adicionando o comportamento combinado de todos os envoltórios a ele.

No nosso exemplo de notificações vamos deixar o simples comportamento de notificação por email dentro da classe `Notificador` base, mas transformar todos os métodos de notificação em decoradores.

Vários métodos de notificação se tornam decoradores.

<!-- image -->

O código cliente vai precisar envolver um objeto notificador básico em um conjunto de decoradores que coincidem com as preferências do cliente. Os objetos resultantes serão estruturados como uma pilha.

As aplicações pode configurar pilhas complexas de notificações decoradores

<!-- image -->

O último decorador na pilha seria o objeto que o cliente realmente trabalha. Como todos os decoradores implementam a mesma interface que o notificador base, o resto do código cliente não quer saber se ele funciona com o objeto "puro" do notificador ou do decorador.

Podemos utilizar a mesma abordagem para vários comportamentos tais como formatação de mensagens ou compor uma lista de recipientes. O cliente pode decorar o objeto com quaisquer decoradores customizados, desde que sigam a mesma interface que os demais.

## Analogia com o mundo real

Você tem um efeito combinado de usar múltiplas peças de roupa.

<!-- image -->

Vestir roupas é um exemplo de usar decoradores. Quando você está com frio, você se envolve com um suéter. Se você ainda sente frio com um suéter, você pode vestir um casaco por cima. Se está chovendo, você pode colocar uma capa de chuva. Todas essas vestimentas "estendem" seu comportamento básico mas não são parte de você, e você pode facilmente remover uma peça de roupa sempre que não precisar mais dela.

## Estrutura

Estrutura do padrão de projeto Decorator

<!-- image -->

1. O **Componente** declara a interface comum tanto para os envoltórios como para os objetos envolvidos.
2. O **Componente Concreto** é uma classe de objetos sendo envolvidos. Ela define o comportamento básico, que pode ser alterado por decoradores.
3. A classe **Decorador Base** tem um campo para referenciar um objeto envolvido. O tipo do campo deve ser declarado assim como a interface do componente para que possa conter ambos os componentes concretos e os decoradores. O decorador base delega todas as operações para o objeto envolvido.
4. Os **Decoradores Concretos** definem os comportamentos adicionais que podem ser adicionados aos componentes dinamicamente. Os decoradores concretos sobrescrevem métodos do decorador base e executam seus comportamentos tanto antes como depois de chamarem o método pai.
5. O **Cliente** pode envolver componentes em múltiplas camadas de decoradors, desde que trabalhe com todos os objetos através da interface do componente.

## Pseudocódigo

Neste exemplo, o padrão **Decorator** lhe permite comprimir e encriptar dados sensíveis independentemente do código que verdadeiramente usa esses dados.

Exemplo da encriptação e compressão com decoradores.

<!-- image -->

A aplicação envolve o objeto da fonte de dados com um par de decoradores. Ambos invólucros mudam a maneira que os dados são escritos e lidos no disco:

- Antes dos dados serem **escritos no disco** , os decoradores encriptam e comprimem eles. A classe original escreve os dados protegidos e encriptados para o arquivo sem saber da mudança.
- Logo antes dos dados serem **lidos do disco** , ele passa pelos mesmos decoradores que descomprimem e decodificam eles.

Os decoradores e a classe da fonte de dados implementam a mesma interface, que os torna intercomunicáveis dentro do código cliente.

## Aplicabilidade

Utilize o padrão Decorator quando você precisa ser capaz de projetar comportamentos adicionais para objetos em tempo de execução sem quebrar o código que usa esses objetos.

O Decorator lhe permite estruturar sua lógica de negócio em camadas, criar um decorador para cada camada, e compor objetos com várias combinações dessa lógica durante a execução. O código cliente pode tratar de todos esses objetos da mesma forma, como todos seguem a mesma interface comum.

Utilize o padrão quando é complicado ou impossível estender o comportamento de um objeto usando herança.

Muitas linguagens de programação tem a palavra chave `final` que pode ser usada para prevenir a extensão de uma classe. Para uma classe final, a única maneira de reutilizar seu comportamento existente seria envolver a classe com seu próprio invólucro usando o padrão Decorator.

## Como implementar

1. Certifique-se que seu domínio de negócio pode ser representado como um componente primário com múltiplas camadas opcionais sobre ele.
2. Descubra quais métodos são comuns tanto para o componente primário e para as camadas opcionais. Crie uma interface componente e declare aqueles métodos ali.
3. Crie uma classe componente concreta e defina o comportamento base nela.
4. Crie uma classe decorador base. Ela deve ter um campo para armazenar uma referência ao objeto envolvido. O campo deve ser declarado com o tipo da interface componente para permitir uma ligação entre os componentes concretos e decoradores. O decorador base deve delegar todo o trabalho para o objeto envolvido.
5. Certifique-se que todas as classes implementam a interface componente.
6. Crie decoradores concretos estendendo-os a partir do decorador base. Um decorador concreto deve executar seu comportamento antes ou depois da chamada para o método pai (que sempre delega para o objeto envolvido).
7. O código cliente deve ser responsável por criar decoradores e compô-los do jeito que o cliente precisa.

## Prós e contras

- Você pode estender o comportamento de um objeto sem fazer um nova subclasse.
- Você pode adicionar ou remover responsabilidades de um objeto no momento da execução.
- Você pode combinar diversos comportamentos ao envolver o objeto com múltiplos decoradores.
- *Princípio de responsabilidade única* . Você pode dividir uma classe monolítica que implementa muitas possíveis variantes de um comportamento em diversas classes menores.

- É difícil remover um invólucro de uma pilha de invólucros.
- É difícil implementar um decorador de tal maneira que seu comportamento não dependa da ordem do pilha de decoradores.
- A configuração inicial do código de camadas pode ficar bastante feia.

## Relações com outros padrões

- O [Adapter](/pt-br/design-patterns/adapter) fornece uma interface completamente diferente para acessar um objeto existente. Por outro lado, com o padrão [Decorator](/pt-br/design-patterns/decorator) , a interface permanece a mesma ou é estendida. Além disso, o *Decorator* oferece suporte à composição recursiva, o que não é possível quando você usa o *Adapter* .
- Com [Adapter](/pt-br/design-patterns/adapter) , você acessa um objeto existente por meio de uma interface diferente. Com [Proxy](/pt-br/design-patterns/proxy) , a interface permanece a mesma. Com [Decorator](/pt-br/design-patterns/decorator) , você acessa o objeto por meio de uma interface aprimorada.
- O [Chain of Responsibility](/pt-br/design-patterns/chain-of-responsibility) e o [Decorator](/pt-br/design-patterns/decorator) têm estruturas de classe muito parecidas. Ambos padrões dependem de composição recursiva para passar a execução através de uma série de objetos. Contudo, há algumas diferenças cruciais. Os handlers do *CoR* podem executar operações arbitrárias independentemente uma das outras. Eles também podem parar o pedido de ser passado adiante em qualquer ponto. Por outro lado, vários *decoradores* podem estender o comportamento do objeto enquanto mantém ele consistente com a interface base. Além disso, os decoradores não tem permissão para quebrar o fluxo do pedido.
- O [Composite](/pt-br/design-patterns/composite) e o [Decorator](/pt-br/design-patterns/decorator) tem diagramas estruturais parecidos já que ambos dependem de composição recursiva para organizar um número indefinido de objetos. Um *Decorador* é como um *Composite* mas tem apenas um componente filho. Há outra diferença significativa: o *Decorador* adiciona responsabilidades adicionais ao objeto envolvido, enquanto que o *Composite* apenas "soma" o resultado de seus filhos. Contudo, os padrões também podem cooperar: você pode usar o *Decorador* para estender o comportamento de um objeto específico na árvore [Composite](/pt-br/design-patterns/composite)
- Projetos que fazem um uso pesado de [Composite](/pt-br/design-patterns/composite) e do [Decorator](/pt-br/design-patterns/decorator) podem se beneficiar com frequência do uso do [Prototype](/pt-br/design-patterns/prototype) . Aplicando o padrão permite que você clone estruturas complexas ao invés de reconstruí-las do zero.
- O [Decorator](/pt-br/design-patterns/decorator) permite que você mude a pele de um objeto, enquanto o [Strategy](/pt-br/design-patterns/strategy) permite que você mude suas entranhas.
- O [Decorator](/pt-br/design-patterns/decorator) e o [Proxy](/pt-br/design-patterns/proxy) têm estruturas semelhantes, mas propósitos muito diferentes. Alguns padrões são construídos no princípio de composição, onde um objeto deve delegar parte do trabalho para outro. A diferença é que o *Proxy* geralmente gerencia o ciclo de vida de seu objeto serviço por conta própria, enquanto que a composição do *decoradores* é sempre controlada pelo cliente.

## Exemplos de código

Decorator em C#

<!-- image -->

Decorator em C++

<!-- image -->

Decorator em Go

<!-- image -->

Decorator em Java

<!-- image -->

Decorator em PHP

<!-- image -->

Decorator em Python

<!-- image -->

Decorator em Ruby

<!-- image -->

Decorator em Rust

<!-- image -->

Decorator em Swift

<!-- image -->

Decorator em TypeScript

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

[Facade](/pt-br/design-patterns/facade)

#### Voltar

[Composite](/pt-br/design-patterns/composite)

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

- Português Brasileiro [English](https://refactoring.guru/design-patterns/decorator) [Español](https://refactoring.guru/es/design-patterns/decorator) [Français](https://refactoring.guru/fr/design-patterns/decorator) [日本語](https://refactoring.guru/ja/design-patterns/decorator) [한국어](https://refactoring.guru/ko/design-patterns/decorator) [Polski](https://refactoring.guru/pl/design-patterns/decorator) [Português Brasileiro](https://refactoring.guru/pt-br/design-patterns/decorator) [Русский](https://refactoring.guru/ru/design-patterns/decorator) [Українська](https://refactoring.guru/uk/design-patterns/decorator) [中文](https://refactoringguru.cn/design-patterns/decorator)
- [Contate-nos](https://feedback.refactoring.guru/?show_feedback_form_private=true)
- [Conectar](https://refactoring.guru/pt-br/login)