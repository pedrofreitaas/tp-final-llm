# Strategy

Também conhecido como: Estratégia

## Propósito

O **Strategy** é um padrão de projeto comportamental que permite que você defina uma família de algoritmos, coloque-os em classes separadas, e faça os objetos deles intercambiáveis.

Padrão de projeto Strategy

<!-- image -->

## Problema

Um dia você decide criar uma aplicação de navegação para viajantes casuais. A aplicação estava centrada em um mapa bonito que ajudava os usuários a se orientarem rapidamente em uma cidade.

Uma das funcionalidades mais pedidas para a aplicação era o planejamento automático de rotas. Um usuário deveria ser capaz de entrar com um endereço e ver a rota mais rápida no mapa.

A primeira versão da aplicação podia apenas construir rotas sobre rodovias, e isso agradou muito quem viaja de carro. Porém aparentemente, nem todo mundo dirige em suas férias. Então com a próxima atualização você adicionou uma opção de construir rotas de caminhada. Logo após isso você adicionou outra opção para permitir que as pessoas usem o transporte público.

Contudo, isso foi apenas o começo. Mais tarde você planejou adicionar um construtor de rotas para ciclistas. E mais tarde, outra opção para construir rotas até todas as atrações turísticas de uma cidade.

O código do navegador ficou muito inchado

<!-- image -->

Embora da perspectiva de negócio a aplicação tenha sido um sucesso, a parte técnica causou a você muitas dores de cabeça. Cada vez que você adicionava um novo algoritmo de roteamento, a classe principal do navegador dobrava de tamanho. Em determinado momento, o monstro se tornou algo muito difícil de se manter.

Qualquer mudança a um dos algoritmos, seja uma simples correção de bug ou um pequeno ajuste no valor das ruas, afetava toda a classe, aumentando a chance de criar um erro no código já existente.

Além disso, o trabalho em equipe se tornou ineficiente. Seus companheiros de equipe, que foram contratados após ao bem sucedido lançamento do produto, se queixavam que gastavam muito tempo resolvendo conflitos de fusão. Implementar novas funcionalidades necessitava mudanças na classe gigantesca, conflitando com os códigos criados por outras pessoas.

## Solução

O padrão Strategy sugere que você pegue uma classe que faz algo específico em diversas maneiras diferentes e extraia todos esses algoritmos para classes separadas chamadas *estratégias* .

A classe original, chamada *contexto* , deve ter um campo para armazenar uma referência para um dessas estratégias. O contexto delega o trabalho para um objeto estratégia ao invés de executá-lo por conta própria.

O contexto não é responsável por selecionar um algoritmo apropriado para o trabalho. Ao invés disso, o cliente passa a estratégia desejada para o contexto. Na verdade, o contexto não sabe muito sobre as estratégias. Ele trabalha com todas elas através de uma interface genérica, que somente expõe um único método para acionar o algoritmo encapsulado dentro da estratégia selecionada.

Desta forma o contexto se torna independente das estratégias concretas, então você pode adicionar novos algoritmos ou modificar os existentes sem modificar o código do contexto ou outras estratégias.

Estratégias de planejamento de rotas

<!-- image -->

Em nossa aplicação de navegação, cada algoritmo de roteamento pode ser extraído para sua própria classe com um único método `construirRota` . O método aceita uma origem e um destino e retorna uma coleção de pontos da rota.

Mesmo dando os mesmos argumentos, cada classe de roteamento pode construir uma rota diferente, a classe navegadora principal não se importa qual algoritmo está selecionado uma vez que seu trabalho primário é renderizar um conjunto de pontos num mapa. A classe tem um método para trocar a estratégia ativa de rotas, então seus clientes, bem como os botões na interface de usuário, podem substituir o comportamento de rotas selecionado por um outro.

## Analogia com o mundo real

Várias estratégias de transporte

<!-- image -->

Imagine que você tem que chegar ao aeroporto. Você pode pegar um ônibus, pedir um táxi, ou subir em sua bicicleta. Essas são suas estratégias de transporte. Você pode escolher uma das estratégias dependendo de fatores como orçamento ou restrições de tempo.

## Estrutura

Estrutura do padrão de projeto Strategy

<!-- image -->

1. O **Contexto** mantém uma referência para uma das estratégias concretas e se comunica com esse objeto através da interface da estratégia.
2. A interface **Estratégia** é comum à todas as estratégias concretas. Ela declara um método que o contexto usa para executar uma estratégia.
3. **Estratégias Concretas** implementam diferentes variações de um algoritmo que o contexto usa.
4. O contexto chama o método de execução no objeto estratégia ligado cada vez que ele precisa rodar um algoritmo. O contexto não sabe qual tipo de estratégia ele está trabalhando ou como o algoritmo é executado.
5. O **Cliente** cria um objeto estratégia específico e passa ele para o contexto. O contexto expõe um setter que permite o cliente mudar a estratégia associada com contexto durante a execução.

## Pseudocódigo

Neste exemplo, o contexto usa múltiplas **estratégias** para executar várias operações aritméticas.

## Aplicabilidade

Utilize o padrão Strategy quando você quer usar diferentes variantes de um algoritmo dentro de um objeto e ser capaz de trocar de um algoritmo para outro durante a execução.

O padrão Strategy permite que você altere indiretamente o comportamento de um objeto durante a execução ao associá-lo com diferentes sub-objetos que pode fazer sub-tarefas específicas em diferentes formas.

Utilize o Strategy quando você tem muitas classes parecidas que somente diferem na forma que elas executam algum comportamento.

O padrão Strategy permite que você extraia o comportamento variante para uma hierarquia de classe separada e combine as classes originais em uma, portando reduzindo código duplicado.

Utilize o padrão para isolar a lógica do negócio de uma classe dos detalhes de implementação de algoritmos que podem não ser tão importantes no contexto da lógica.

O padrão Strategy permite que você isole o código, dados internos, e dependências de vários algoritmos do restante do código. Vários clientes podem obter uma simples interface para executar os algoritmos e trocá-los durante a execução do programa.

Utilize o padrão quando sua classe tem um operador condicional muito grande que troca entre diferentes variantes do mesmo algoritmo.

O padrão Strategy permite que você se livre dessa condicional ao extrair todos os algoritmos para classes separadas, todos eles implementando a mesma interface. O objeto original delega a execução de um desses objetos, ao invés de implementar todas as variantes do algoritmo.

## Como implementar

1. Na classe contexto, identifique um algoritmo que é sujeito a frequentes mudanças. Pode ser também uma condicional enorme que seleciona e executa uma variante do mesmo algoritmo durante a execução do programa.
2. Declare a interface da estratégia comum para todas as variantes do algoritmo.
3. Um por um, extraia todos os algoritmos para suas próprias classes. Elas devem todas implementar a interface estratégia.
4. Na classe contexto, adicione um campo para armazenar uma referência a um objeto estratégia. Forneça um setter para substituir valores daquele campo. O contexto deve trabalhar com o objeto estratégia somente através da interface estratégia. O contexto pode definir uma interface que deixa a estratégia acessar seus dados.
5. Os Clientes do contexto devem associá-lo com uma estratégia apropriada que coincide com a maneira que esperam que o contexto atue em seu trabalho primário.

## Prós e contras

- Você pode trocar algoritmos usados dentro de um objeto durante a execução.
- Você pode isolar os detalhes de implementação de um algoritmo do código que usa ele.
- Você pode substituir a herança por composição.
- *Princípio aberto/fechado* . Você pode introduzir novas estratégias sem mudar o contexto.

- Se você só tem um par de algoritmos e eles raramente mudam, não há motivo real para deixar o programa mais complicado com novas classes e interfaces que vêm junto com o padrão.
- Os Clientes devem estar cientes das diferenças entre as estratégias para serem capazes de selecionar a adequada.
- Muitas linguagens de programação modernas tem suporte do tipo funcional que permite que você implemente diferentes versões de um algoritmo dentro de um conjunto de funções anônimas. Então você poderia usar essas funções exatamente como se estivesse usando objetos estratégia, mas sem inchar seu código com classes e interfaces adicionais.

## Relações com outros padrões

- O [Bridge](/pt-br/design-patterns/bridge) , [State](/pt-br/design-patterns/state) , [Strategy](/pt-br/design-patterns/strategy) (e de certa forma o [Adapter](/pt-br/design-patterns/adapter) ) têm estruturas muito parecidas. De fato, todos esses padrões estão baseados em composição, o que é delegar o trabalho para outros objetos. Contudo, eles todos resolvem problemas diferentes. Um padrão não é apenas uma receita para estruturar seu código de uma maneira específica. Ele também pode comunicar a outros desenvolvedores o problema que o padrão resolve.
- O [Command](/pt-br/design-patterns/command) e o [Strategy](/pt-br/design-patterns/strategy) podem ser parecidos porque você pode usar ambos para parametrizar um objeto com alguma ação. Contudo, eles têm propósitos bem diferentes.
    - Você pode usar o *Command* para converter qualquer operação em um objeto. Os parâmetros da operação se transformam em campos daquele objeto. A conversão permite que você atrase a execução de uma operação, transforme-a em uma fila, armazene o histórico de comandos, envie comandos para serviços remotos, etc.
    - Por outro lado, o *Strategy* geralmente descreve diferentes maneiras de fazer a mesma coisa, permitindo que você troque esses algoritmos dentro de uma única classe contexto.
- O [Decorator](/pt-br/design-patterns/decorator) permite que você mude a pele de um objeto, enquanto o [Strategy](/pt-br/design-patterns/strategy) permite que você mude suas entranhas.
- O [Template Method](/pt-br/design-patterns/template-method) é baseado em herança: ele permite que você altere partes de um algoritmo ao estender essas partes em subclasses. O [Strategy](/pt-br/design-patterns/strategy) é baseado em composição: você pode alterar partes do comportamento de um objeto ao suprir ele como diferentes estratégias que correspondem a aquele comportamento. O *Template Method* funciona a nível de classe, então é estático. O *Strategy* trabalha a nível de objeto, permitindo que você troque os comportamentos durante a execução.
- O [State](/pt-br/design-patterns/state) pode ser considerado como uma extensão do [Strategy](/pt-br/design-patterns/strategy) . Ambos padrões são baseados em composição: eles mudam o comportamento do contexto ao delegar algum trabalho para objetos auxiliares. O *Strategy* faz esses objetos serem completamente independentes e alheios entre si. Contudo, o *State* não restringe dependências entre estados concretos, permitindo que eles alterem o estado do contexto à vontade.

## Exemplos de código

Strategy em C#

<!-- image -->

Strategy em C++

<!-- image -->

Strategy em Go

<!-- image -->

Strategy em Java

<!-- image -->

Strategy em PHP

<!-- image -->

Strategy em Python

<!-- image -->

Strategy em Ruby

<!-- image -->

Strategy em Rust

<!-- image -->

Strategy em Swift

<!-- image -->

Strategy em TypeScript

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

[Template Method](/pt-br/design-patterns/template-method)

#### Voltar

[State](/pt-br/design-patterns/state)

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

- Português Brasileiro [English](https://refactoring.guru/design-patterns/strategy) [Español](https://refactoring.guru/es/design-patterns/strategy) [Français](https://refactoring.guru/fr/design-patterns/strategy) [日本語](https://refactoring.guru/ja/design-patterns/strategy) [한국어](https://refactoring.guru/ko/design-patterns/strategy) [Polski](https://refactoring.guru/pl/design-patterns/strategy) [Português Brasileiro](https://refactoring.guru/pt-br/design-patterns/strategy) [Русский](https://refactoring.guru/ru/design-patterns/strategy) [Українська](https://refactoring.guru/uk/design-patterns/strategy) [中文](https://refactoringguru.cn/design-patterns/strategy)
- [Contate-nos](https://feedback.refactoring.guru/?show_feedback_form_private=true)
- [Conectar](https://refactoring.guru/pt-br/login)