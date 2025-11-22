# Command

Também conhecido como: Comando, Ação, Action, Transação, Transaction

## Propósito

O **Command** é um padrão de projeto comportamental que transforma um pedido em um objeto independente que contém toda a informação sobre o pedido. Essa transformação permite que você parameterize métodos com diferentes pedidos, atrase ou coloque a execução do pedido em uma fila, e suporte operações que não podem ser feitas.

Padrão de projeto Command

<!-- image -->

## Problema

Imagine que você está trabalhando em uma nova aplicação de editor de texto. Sua tarefa atual é criar uma barra de tarefas com vários botões para várias operações do editor. Você criou uma classe `Botão` muito bacana que pode ser usada para botões na barra de tarefas, bem como para botões genéricos de diversas caixas de diálogo.

Problema resolvido pelo padrão Command

<!-- image -->

Embora todos esses botões pareçam similares, eles todos devem fazer coisas diferentes. Aonde você deveria colocar o código para os vários handlers de cliques desses botões? A solução mais simples é criar um monte de subclasses para cada local que o botão for usado. Essas subclasses conteriam o código que teria que ser executado em um clique de botão.

Várias subclasses de botões

<!-- image -->

Não demora muito e você percebe que essa abordagem é falha. Primeiro você tem um enorme número de subclasses, e isso seria okay se você não arriscasse quebrar o código dentro dessas subclasses cada vez que você modificar a classe base `Botão` . Colocando em miúdos: seu código GUI se torna absurdamente dependente de um código volátil da lógica do negócio.

Várias classes implementam a mesma funcionalidade

<!-- image -->

E aqui está a parte mais feia. Algumas operações, tais como copiar/colar texto, precisariam ser invocadas de diversos lugares. Por exemplo, um usuário poderia criar um pequeno botão "Copiar" na barra de ferramentas, ou copiar alguma coisa através do menu de contexto, ou apenas apertando `Crtl+C` no teclado.

Inicialmente, quando sua aplicação só tinha a barra de ferramentas, tudo bem colocar a implementação de várias operações dentro das subclasses do botão. Em outras palavras, ter o código de cópia de texto dentro da subclasse `BotãoCópia` parecia certo. Mas então, quando você implementou menus de contexto, atalhos, e outras coisas, você teve que ou duplicar o código da operação em muitas classes ou fazer menus dependentes de botões, o que é uma opção ainda pior.

## Solução

Um bom projeto de software quase sempre se baseia no princípio da separação de interesses, o que geralmente resulta em dividir a aplicação em camadas. O exemplo mais comum: uma camada para a interface gráfica do usuário e outra camada para a lógica do negócio. A camada GUI é responsável por renderizar uma bonita imagem na tela, capturando quaisquer dados e mostrando resultados do que o usuário e a aplicação estão fazendo. Contudo, quando se trata de fazer algo importante, como calcular a trajetória da lua ou compor um relatório anual, a camada GUI delega o trabalho para a camada inferior da lógica do negócio.

Dentro do código pode parecer assim: um objeto GUI chama um método da lógica do negócio, passando alguns argumentos. Este processo é geralmente descrito como um objeto mandando um *pedido* para outro.

Os objetos GUI podem acessar os objetos da lógica do negócio diretamente.

<!-- image -->

O padrão Command sugere que os objetos GUI não enviem esses pedidos diretamente. Ao invés disso, você deve extrair todos os detalhes do pedido, tais como o objeto a ser chamado, o nome do método, e a lista de argumentos em uma classe *comando* separada que tem apenas um método que aciona esse pedido.

Objetos comando servem como links entre vários objetos GUI e de lógica de negócio. De agora em diante, o objeto GUI não precisa saber qual objeto de lógica do negócio irá receber o pedido e como ele vai ser processado. O objeto GUI deve acionar o comando, que irá lidar com todos os detalhes.

Acessando a lógica do negócio através do comando.

<!-- image -->

O próximo passo é fazer seus comandos implementarem a mesma interface. Geralmente é apenas um método de execução que não pega parâmetros. Essa interface permite que você use vários comandos com o mesmo remetente do pedido, sem acoplá-lo com as classes concretas dos comandos. Como um bônus, agora você pode trocar os objetos comando ligados ao remetente, efetivamente mudando o comportamento do remetente no momento da execução.

Você pode ter notado uma peça faltante nesse quebra cabeças, que são os parâmetros do pedido. Um objeto GUI pode ter fornecido ao objeto da camada de negócio com alguns parâmetros, como deveremos passar os detalhes do pedido para o destinatário? Parece que o comando deve ser ou pré configurado com esses dados, ou ser capaz de obtê-los por conta própria.

Os objetos GUI delegam o trabalho aos comandos.

<!-- image -->

Vamos voltar ao nosso editor de texto. Após aplicarmos o padrão Command, nós não mais precisamos de todas aquelas subclasses de botões para implementar vários comportamentos de cliques. É suficiente colocar apenas um campo na classe `Botão` base que armazena a referência para um objeto comando e faz o botão executar aquele comando com um clique.

Você vai implementar um monte de classes comando para cada possível operação e ligá-los aos seus botões em particular, dependendo do comportamento desejado para os botões.

Outros elementos GUI, tais como menus, atalhos, ou caixas de diálogo inteiras, podem ser implementados da mesma maneira. Eles serão ligados a um comando que será executado quando um usuário interage com um elemento GUI. Como você provavelmente adivinhou, os elementos relacionados a mesma operação serão ligados aos mesmos comandos, prevenindo a duplicação de código.

Como resultado, os comandos se tornam uma camada intermédia conveniente que reduz o acoplamento entre as camadas GUI e de lógica do negócio. E isso é apenas uma fração dos benefícios que o padrão Command pode oferecer.

## Analogia com o mundo real

Fazendo um pedido em um restaurante.

<!-- image -->

Após uma longa caminhada pela cidade, você chega a um restaurante bacana e senta numa mesa perto da janela. Um garçom amigável se aproxima e rapidamente recebe seu pedido, escrevendo-o em um pedaço de papel. O garçom vai até a cozinha e prende o pedido em uma parede. Após algum tempo, o pedido chega até o chef, que o lê e cozinha a refeição de acordo. O cozinheiro coloca a refeição em uma bandeja junto com o pedido. O garçom acha a bandeja, verifica o pedido para garantir que é aquilo que você queria, e o traz para sua mesa.

O pedido no papel serve como um comando. Ele permanece em uma fila até que o chef esteja pronto para serví-lo. O pedido contém todas as informações relevantes necessárias para cozinhar a refeição. Ele permite ao chef começar a cozinhar imediatamente ao invés de ter que ir até você para clarificar os detalhes do pedido pessoalmente.

## Estrutura

Estrutura do padrão de projeto Command

<!-- image -->

1. A classe **Remetente** (também conhecida como *invocadora* ) é responsável por iniciar os pedidos. Essa classe deve ter um campo para armazenar a referência para um objeto comando. O remetente aciona aquele comando ao invés de enviar o pedido diretamente para o destinatário. Observe que o remetente não é responsável por criar o objeto comando. Geralmente ele é pré criado através de um construtor do cliente.
2. A interface **Comando** geralmente declara apenas um único método para executar o comando.
3. **Comandos Concretos** implementam vários tipos de pedidos. Um comando concreto não deve realizar o trabalho por conta própria, mas passar a chamada para um dos objetos da lógica do negócio. Contudo, para simplificar o código, essas classes podem ser fundidas. Os parâmetros necessários para executar um método em um objeto destinatário podem ser declarados como campos no comando concreto. Você pode tornar os objetos comando imutáveis ao permitir que apenas inicializem esses campos através do construtor.
4. A classe **Destinatária** contém a lógica do negócio. Quase qualquer objeto pode servir como um destinatário. A maioria dos comandos apenas lida com os detalhes de como um pedido é passado para o destinatário, enquanto que o destinatário em si executa o verdadeiro trabalho.
5. O **Cliente** cria e configura objetos comando concretos. O cliente deve passar todos os parâmetros do pedido, incluindo uma instância do destinatário, para o construtor do comando. Após isso, o comando resultante pode ser associado com um ou múltiplos destinatários.

## Pseudocódigo

Neste exemplo, o padrão **Command** ajuda a manter um registro da história de operações executadas e torna possível reverter uma operação se necessário.

Operações não executáveis em um editor de texto.

<!-- image -->

Os comandos que resultam de mudanças de estado do editor (por exemplo, cortando e colando) fazem uma cópia de backup do estado do editor antes de executarem  uma operação associada com o comando. Após o comando ser executado, ele é colocado em um histórico de comando (uma pilha de objetos comando) junto com a cópia de backup do estado do editor naquele momento. Mais tarde, se o usuário precisa reverter uma operação, a aplicação pode pegar o comando mais recente do histórico, ler o backup associado ao estado do editor, e restaurá-lo.

O código cliente (elementos GUI, histórico de comandos, etc.) não é acoplado às classes comando concretas porque ele trabalha com comandos através da interface comando. Essa abordagem permite que você introduza novos comandos na aplicação sem quebrar o código existente.

## Aplicabilidade

Utilize o padrão Command quando você quer parametrizar objetos com operações.

O padrão Command podem tornar uma chamada específica para um método em um objeto separado. Essa mudança abre várias possibilidades de usos interessantes: você pode passar comandos como argumentos do método, armazená-los dentro de outros objetos, trocar comandos ligados no momento de execução, etc.

Aqui está um exemplo: você está desenvolvendo um componente GUI como um menu de contexto, e você quer que os usuários sejam capazes de configurar os items do menu que aciona as operações quando um usuário clica em um item.

Utilize o padrão Command quando você quer colocar operações em fila, agendar sua execução, ou executá-las remotamente.

Como qualquer outro objeto, um comando pode ser serializado, o que significa convertê-lo em uma string que pode ser facilmente escrita em um arquivo ou base de dados. Mais tarde a string pode ser restaurada no objeto comando inicial. Dessa forma você pode adiar e agendar execuções do comando. Mas isso não é tudo! Da mesma forma, você pode colocar em fila, fazer registro de log ou enviar comandos por uma rede.

Utilize o padrão Command quando você quer implementar operações reversíveis.

Embora haja muitas formas de implementar o desfazer/refazer, o padrão Command é talvez a mais popular de todas.

Para ser capaz de reverter operações, você precisa implementar o histórico de operações realizadas. O histórico do comando é uma pilha que contém todos os objetos comando executados junto com seus backups do estado da aplicação relacionados.

Esse método tem duas desvantagens. Primeiro, se não for fácil salvar o estado da aplicação por parte dela ser privada. Esse problema pode ser facilmente mitigado com o padrão [Memento](/pt-br/design-patterns/memento) .

Segundo, os backups de estado podem consumir uma considerável quantidade de RAM. Portanto, algumas vezes você pode recorrer a uma implementação alternativa: ao invés de restaurar a um estado passado, o comando faz a operação inversa. A operação reversa também cobra um preço: ela pode ter sua implementação difícil ou até impossível.

## Como implementar

1. Declare a interface comando com um único método de execução.
2. Comece extraindo pedidos para dentro de classes concretas comando que implementam a interface comando. Cada classe deve ter um conjunto de campos para armazenar os argumentos dos pedidos junto com uma referência ao objeto destinatário real. Todos esses valores devem ser inicializados através do construtor do comando.
3. Identifique classes que vão agir como *remetentes* . Adicione os campos para armazenar comandos nessas classes. Remetentes devem sempre comunicar-se com seus comandos através da interface comando. Remetentes geralmente não criam objetos comando por conta própria, mas devem obtê-los do código cliente.
4. Mude os remetentes para que executem o comando ao invés de enviar o pedido para o destinatário diretamente.
5. O cliente deve inicializar objetos na seguinte ordem:
    - Crie os destinatários.
    - Crie os comandos, e os associe com os destinatários se necessário.
    - Crie os remetentes, e os associe com os comandos específicos.

## Prós e contras

- *Princípio de responsabilidade única* . Você pode desacoplar classes que invocam operações de classes que fazem essas operações.
- *Princípio aberto/fechado* . Você pode introduzir novos comandos na aplicação sem quebrar o código cliente existente.
- Você pode implementar desfazer/refazer.
- Você pode implementar a execução adiada de operações.
- Você pode montar um conjunto de comandos simples em um complexo.

- O código pode ficar mais complicado uma vez que você está introduzindo uma nova camada entre remetentes e destinatários.

## Relações com outros padrões

- O [Chain of Responsibility](/pt-br/design-patterns/chain-of-responsibility) , [Command](/pt-br/design-patterns/command) , [Mediator](/pt-br/design-patterns/mediator) e [Observer](/pt-br/design-patterns/observer) abrangem várias maneiras de se conectar remetentes e destinatários de pedidos:
    - O *Chain of Responsibility* passa um pedido sequencialmente ao longo de um corrente dinâmica de potenciais destinatários até que um deles atua no pedido.
    - O *Command* estabelece conexões unidirecionais entre remetentes e destinatários.
    - O *Mediator* elimina as conexões diretas entre remetentes e destinatários, forçando-os a se comunicar indiretamente através de um objeto mediador.
    - O *Observer* permite que destinatários inscrevam-se ou cancelem sua inscrição dinamicamente para receber pedidos.
- Handlers em uma [Chain of Responsibility](/pt-br/design-patterns/chain-of-responsibility) podem ser implementados como [comandos](/pt-br/design-patterns/command) . Neste caso, você pode executar várias operações diferentes sobre o mesmo objeto contexto, representado por um pedido. Contudo, há outra abordagem, onde o próprio pedido é um objeto *comando* . Neste caso, você pode executar a mesma operação em uma série de diferentes contextos ligados em uma corrente.
- Você pode usar o [Command](/pt-br/design-patterns/command) e o [Memento](/pt-br/design-patterns/memento) juntos quando implementando um "desfazer". Neste caso, os comandos são responsáveis pela realização de várias operações sobre um objeto alvo, enquanto que os mementos salvam o estado daquele objeto momentos antes de um comando ser executado.
- O [Command](/pt-br/design-patterns/command) e o [Strategy](/pt-br/design-patterns/strategy) podem ser parecidos porque você pode usar ambos para parametrizar um objeto com alguma ação. Contudo, eles têm propósitos bem diferentes.
    - Você pode usar o *Command* para converter qualquer operação em um objeto. Os parâmetros da operação se transformam em campos daquele objeto. A conversão permite que você atrase a execução de uma operação, transforme-a em uma fila, armazene o histórico de comandos, envie comandos para serviços remotos, etc.
    - Por outro lado, o *Strategy* geralmente descreve diferentes maneiras de fazer a mesma coisa, permitindo que você troque esses algoritmos dentro de uma única classe contexto.
- O [Prototype](/pt-br/design-patterns/prototype) pode ajudar quando você precisa salvar cópias de [comandos](/pt-br/design-patterns/command) no histórico.
- Você pode tratar um [Visitor](/pt-br/design-patterns/visitor) como uma poderosa versão do padrão [Command](/pt-br/design-patterns/command) . Seus objetos podem executar operações sobre vários objetos de diferentes classes.

## Exemplos de código

Command em C#

<!-- image -->

Command em C++

<!-- image -->

Command em Go

<!-- image -->

Command em Java

<!-- image -->

Command em PHP

<!-- image -->

Command em Python

<!-- image -->

Command em Ruby

<!-- image -->

Command em Rust

<!-- image -->

Command em Swift

<!-- image -->

Command em TypeScript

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

[Iterator](/pt-br/design-patterns/iterator)

#### Voltar

[Chain of Responsibility](/pt-br/design-patterns/chain-of-responsibility)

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

- Português Brasileiro [English](https://refactoring.guru/design-patterns/command) [Español](https://refactoring.guru/es/design-patterns/command) [Français](https://refactoring.guru/fr/design-patterns/command) [日本語](https://refactoring.guru/ja/design-patterns/command) [한국어](https://refactoring.guru/ko/design-patterns/command) [Polski](https://refactoring.guru/pl/design-patterns/command) [Português Brasileiro](https://refactoring.guru/pt-br/design-patterns/command) [Русский](https://refactoring.guru/ru/design-patterns/command) [Українська](https://refactoring.guru/uk/design-patterns/command) [中文](https://refactoringguru.cn/design-patterns/command)
- [Contate-nos](https://feedback.refactoring.guru/?show_feedback_form_private=true)
- [Conectar](https://refactoring.guru/pt-br/login)